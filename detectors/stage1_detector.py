import cv2
import numpy as np
from config import *

def stage1_detect(img, threshold):

    small = cv2.resize(
        img,
        (IMAGE_SIZE // STAGE1_DOWNSAMPLE,
         IMAGE_SIZE // STAGE1_DOWNSAMPLE)
    )

    mean = np.mean(small)

    diff = np.abs(small - mean)

    score = np.max(diff)

    return score > threshold