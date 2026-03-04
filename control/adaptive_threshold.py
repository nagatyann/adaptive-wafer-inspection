from config import *

class AdaptiveThreshold:

    def __init__(self):

        self.threshold = INITIAL_THRESHOLD
        self.total = 0
        self.normal = 0

    def update(self, stage2_called):

        self.total += 1

        if not stage2_called:
            self.normal += 1

        if self.total >= WINDOW:

            rate = self.normal / self.total

            if rate > 0.97:
                self.threshold += 2

            elif rate < 0.85:
                self.threshold -= 2

            self.total = 0
            self.normal = 0