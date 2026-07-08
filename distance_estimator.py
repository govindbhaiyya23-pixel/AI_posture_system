import config


KNOWN_DISTANCE = 60      # cm
KNOWN_WIDTH = 40         # cm

FOCAL_LENGTH = 700


def estimate_distance(shoulder_width_pixels):

    if shoulder_width_pixels <= 0:
        return 0

    distance = (KNOWN_WIDTH * FOCAL_LENGTH) / shoulder_width_pixels

    return round(distance, 1)


def distance_status(distance):

    if distance == 0:
        return "Unknown"

    if distance < config.TOO_CLOSE:
        return "Too Close"

    if distance > config.TOO_FAR:
        return "Too Far"

    return "Ideal"