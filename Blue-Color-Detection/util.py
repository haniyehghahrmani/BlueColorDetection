import numpy as np
import cv2


def get_limits(color):
    c = np.uint8([[color]])
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)

    lower_limit = np.array(
        [hsvC[0][0][0] - 25, 100, 100], dtype=np.uint8
    )
    upper_limit = np.array(
        [hsvC[0][0][0] + 10, 255, 255], dtype=np.uint8
    )

    return lower_limit, upper_limit
