import time

class Throughput:

    def __init__(self):

        self.start = time.time()
        self.count = 0

    def update(self):

        self.count += 1

    def result(self):

        elapsed = time.time() - self.start

        throughput = self.count / elapsed

        return elapsed, throughput