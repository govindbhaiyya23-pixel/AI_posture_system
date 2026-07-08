import math


def calculate_angle(a, b, c):
    """
    Calculate angle between three points.
    """

    angle = math.degrees(
        math.atan2(c[1]-b[1], c[0]-b[0]) -
        math.atan2(a[1]-b[1], a[0]-b[0])
    )

    angle = abs(angle)

    if angle > 180:
        angle = 360 - angle

    return angle


def calculate_distance(p1, p2):
    """
    Pixel distance between two points.
    """

    return math.sqrt(
        (p2[0]-p1[0])**2 +
        (p2[1]-p1[1])**2
    )


def calculate_head_tilt(left_eye, right_eye):
    """
    Calculate head tilt angle.
    Positive = tilted right
    Negative = tilted left
    Around 0 = straight
    """

    dx = right_eye[0] - left_eye[0]
    dy = right_eye[1] - left_eye[1]

    angle = math.degrees(math.atan2(dy, dx))

    return angle

def posture_score(neck_angle, spine_angle):

    score = 100

    if neck_angle < 145:
        score -= 20

    if neck_angle < 130:
        score -= 20

    if spine_angle < 160:
        score -= 30

    if spine_angle < 145:
        score -= 30

    return max(score, 0)


def get_posture_status(score):

    if score >= 90:
        return "Excellent"

    elif score >= 75:
        return "Good"

    elif score >= 60:
        return "Average"

    elif score >= 40:
        return "Poor"

    else:
        return "Very Poor"