import cv2
import time
import pyttsx3
import numpy as np

from posture_detector import PoseDetector
from pose_utils import (
    calculate_angle,
    calculate_distance,
    calculate_head_tilt,
    posture_score,
    get_posture_status
)

from posture_classifier import (
    classify_posture,
    detect_position,
    head_tilt_status
)

from distance_estimator import (
    estimate_distance,
    distance_status
)

from dashboard import draw_dashboard
from logger import Logger
from report_generator import generate_report

import config


# -----------------------------
# INITIALIZATION
# -----------------------------

engine = pyttsx3.init()

cap = cv2.VideoCapture(config.CAMERA_ID)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

detector = PoseDetector()

logger = Logger()

fullscreen = False

cv2.namedWindow(config.WINDOW_NAME, cv2.WINDOW_NORMAL)
cv2.resizeWindow(
    config.WINDOW_NAME,
    config.WINDOW_WIDTH,
    config.WINDOW_HEIGHT
)

start_time = time.time()

prev_time = time.time()

bad_start = None

bad_time_total = 0

alerts = 0

alert_given = False

scores = []
while True:

    success, frame = cap.read()

    if not success:
        break

    frame, results = detector.detect_pose(frame)

    h, w, _ = frame.shape

    posture = "No Person"

    position = "-"

    distance = 0

    score = 0

    neck_angle = 0

    spine_angle = 0

    head_angle = 0

    color = config.WHITE

    session_time = time.time() - start_time

    if results.pose_landmarks:

        lm = results.pose_landmarks.landmark

        left_eye = (
            int(lm[2].x * w),
            int(lm[2].y * h)
        )

        right_eye = (
            int(lm[5].x * w),
            int(lm[5].y * h)
        )

        left_ear = (
            int(lm[7].x * w),
            int(lm[7].y * h)
        )

        left_shoulder = (
            int(lm[11].x * w),
            int(lm[11].y * h)
        )

        right_shoulder = (
            int(lm[12].x * w),
            int(lm[12].y * h)
        )

        left_hip = (
            int(lm[23].x * w),
            int(lm[23].y * h)
        )

        left_knee = (
            int(lm[25].x * w),
            int(lm[25].y * h)
        )

        neck_angle = calculate_angle(
            left_eye,
            left_ear,
            left_shoulder
        )

        spine_angle = calculate_angle(
            left_shoulder,
            left_hip,
            left_knee
        )

        head_angle = calculate_head_tilt(
            left_eye,
            right_eye
        )

        shoulder_width = calculate_distance(
            left_shoulder,
            right_shoulder
        )

        distance = estimate_distance(
            shoulder_width
        )

        distance_text = distance_status(distance)

        left_ankle = (
    int(lm[27].x * w),
    int(lm[27].y * h)
)

        position = detect_position(
        left_hip,
        left_knee,
        left_ankle
        )

        posture = classify_posture(
            neck_angle,
            spine_angle
        )

        score = posture_score(
            neck_angle,
            spine_angle
        )

        scores.append(score)
                # -----------------------------
        # ALERT SYSTEM
        # -----------------------------

        if posture == "BAD":

            color = config.RED

            if bad_start is None:
                bad_start = time.time()

            bad_time = time.time() - bad_start

            if bad_time >= config.ALARM_TIME and not alert_given:

                engine.say("Please correct your posture")
                engine.runAndWait()

                alerts += 1
                alert_given = True

        else:

            color = config.GREEN

            if bad_start is not None:
                bad_time_total += time.time() - bad_start

            bad_start = None
            alert_given = False

        # -----------------------------
        # SAVE DATA
        # -----------------------------

        logger.log(
            neck_angle,
            spine_angle,
            score,
            posture,
            position,
            distance
        )

    # -----------------------------
    # FPS
    # -----------------------------

    current_time = time.time()

    fps = 1 / (current_time - prev_time)

    prev_time = current_time

    # -----------------------------
    # DASHBOARD
    # -----------------------------

    draw_dashboard(
        frame,
        posture,
        score,
        neck_angle,
        spine_angle,
        distance,
        position,
        fps,
        session_time,
        alerts
    )

    # -----------------------------
    # DISTANCE WARNING
    # -----------------------------

    if distance != 0:

        status = distance_status(distance)

        if status == "Too Close":

            cv2.putText(
                frame,
                "MOVE AWAY FROM CAMERA",
                (30,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                config.RED,
                3
            )

        elif status == "Too Far":

            cv2.putText(
                frame,
                "MOVE CLOSER TO CAMERA",
                (30,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                config.YELLOW,
                3
            )

    # -----------------------------
    # HEAD TILT
    # -----------------------------

    tilt = head_tilt_status(head_angle)

    if tilt != "Straight":

        cv2.putText(
        frame,
        tilt,
        (30, 90),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        config.ORANGE,
        2
    )

    # -----------------------------
    # HELP
    # -----------------------------

    cv2.putText(
        frame,
        "F = Fullscreen | ESC = Window | Q = Quit",
        (20, frame.shape[0]-20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        config.WHITE,
        2
    )

    cv2.imshow(config.WINDOW_NAME, frame)

    # -----------------------------
    # KEYBOARD
    # -----------------------------

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

    elif key == ord("f"):

        fullscreen = not fullscreen

        if fullscreen:

            cv2.setWindowProperty(
                config.WINDOW_NAME,
                cv2.WND_PROP_FULLSCREEN,
                cv2.WINDOW_FULLSCREEN
            )

        else:

            cv2.setWindowProperty(
                config.WINDOW_NAME,
                cv2.WND_PROP_FULLSCREEN,
                cv2.WINDOW_NORMAL
            )

    elif key == 27:

        fullscreen = False

        cv2.setWindowProperty(
            config.WINDOW_NAME,
            cv2.WND_PROP_FULLSCREEN,
            cv2.WINDOW_NORMAL
        )

# -----------------------------
# SAVE CSV
# -----------------------------

df = logger.save(config.CSV_FILE)
# -----------------------------
# PDF REPORT
# -----------------------------

average_score = sum(scores) / len(scores) if scores else 0

generate_report(
    f"{config.REPORT_FOLDER}/Posture_Report.pdf",
    session_time,
    average_score,
    bad_time_total,
    alerts,
    df
)

# -----------------------------
# CLEANUP
# -----------------------------

cap.release()

cv2.destroyAllWindows()