import cv2
import config


def draw_dashboard(frame,
                   posture,
                   score,
                   neck_angle,
                   spine_angle,
                   distance,
                   position,
                   fps,
                   session_time,
                   alerts):

    h, w, _ = frame.shape

    panel_width = 320

    cv2.rectangle(
        frame,
        (w-panel_width, 0),
        (w, h),
        (35, 35, 35),
        -1
    )

    y = 40

    cv2.putText(frame, "AI POSTURE SYSTEM",
                (w-panel_width+20, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                config.WHITE,
                2)

    y += 50

    info = [
        ("Status", posture),
        ("Score", f"{score}%"),
        ("Neck", f"{int(neck_angle)} deg"),
        ("Spine", f"{int(spine_angle)} deg"),
        ("Distance", f"{distance} cm"),
        ("Mode", position),
        ("FPS", str(int(fps))),
        ("Session", f"{int(session_time)} s"),
        ("Alerts", str(alerts))
    ]

    for title, value in info:

        cv2.putText(
            frame,
            title,
            (w-panel_width+20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            config.YELLOW,
            2
        )

        cv2.putText(
            frame,
            str(value),
            (w-panel_width+150, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            config.WHITE,
            2
        )

        y += 45

    return frame