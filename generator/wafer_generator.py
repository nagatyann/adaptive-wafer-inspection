import numpy as np
import cv2
import random
from config import *

def generate_wafer():

    base = np.zeros((IMAGE_SIZE, IMAGE_SIZE), dtype=np.uint8)

    center = IMAGE_SIZE // 2

    for r in range(40, center, 40):
        cv2.circle(base, (center, center), r, 120 + r % 20, 2)

    noise = np.random.normal(0, 8, base.shape)

    img = base + noise
    img = np.clip(img, 0, 255).astype(np.uint8)

    has_defect = False
    defect_type = None

    if random.random() < DEFECT_PROB:

        has_defect = True

        if random.random() < 0.5:

            defect_type = "particle"

            x = random.randint(50, IMAGE_SIZE-50)
            y = random.randint(50, IMAGE_SIZE-50)

            cv2.circle(img,(x,y),5,255,-1)

        else:

            defect_type = "scratch"

            x1 = random.randint(0,IMAGE_SIZE)
            y1 = random.randint(0,IMAGE_SIZE)

            x2 = x1 + random.randint(-60,60)
            y2 = y1 + random.randint(-60,60)

            cv2.line(img,(x1,y1),(x2,y2),255,2)

    return img, has_defect, defect_type