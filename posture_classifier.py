import math
import config


def classify_posture(neck_angle, spine_angle):
    """
    Classify posture based on neck and spine angles.
    """
    if neck_angle >= config.NECK_THRESHOLD and spine_angle >= config.SPINE_THRESHOLD:
        return "GOOD"
    else:
        return "BAD"


def detect_position(hip, knee, ankle):
    """
    Detect whether the person is sitting or standing.
    """

    thigh_length = math.dist(hip, knee)
    leg_length = math.dist(knee, ankle)

    ratio = thigh_length / (leg_length + 1)

    if ratio > 0.85:
        return "Standing"
    else:
        return "Sitting"


def head_tilt_status(angle):
    """
    Detect head tilt direction.
    """

    if abs(angle) <= 8:
        return "Straight"

    elif angle > 8:
        return "Tilted Right"

    else:
        return "Tilted Left"