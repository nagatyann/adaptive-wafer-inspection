import time
from generator.wafer_generator import generate_wafer
from detectors.stage1_detector import stage1_detect
from detectors.stage2_detector import stage2_detect
from control.adaptive_threshold import AdaptiveThreshold
from config import *

def run_baseline():

    start = time.time()

    for _ in range(TOTAL_IMAGES):

        img, truth, _ = generate_wafer()
        stage2_detect(img)

    elapsed = time.time() - start

    return TOTAL_IMAGES / elapsed


def run_two_stage():

    start = time.time()

    for _ in range(TOTAL_IMAGES):

        img, truth, _ = generate_wafer()

        if stage1_detect(img, INITIAL_THRESHOLD):
            stage2_detect(img)

    elapsed = time.time() - start

    return TOTAL_IMAGES / elapsed


def run_adaptive():

    controller = AdaptiveThreshold()

    start = time.time()

    for _ in range(TOTAL_IMAGES):

        img, truth, _ = generate_wafer()

        stage2_needed = stage1_detect(img, controller.threshold)

        if stage2_needed:
            stage2_detect(img)

        controller.update(stage2_needed)

    elapsed = time.time() - start

    return TOTAL_IMAGES / elapsed