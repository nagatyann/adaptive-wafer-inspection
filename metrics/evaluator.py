class Evaluator:

    def __init__(self):

        self.TP = 0
        self.FP = 0
        self.FN = 0
        self.TN = 0

    def update(self, truth, detected):

        if truth and detected:
            self.TP += 1

        elif not truth and detected:
            self.FP += 1

        elif truth and not detected:
            self.FN += 1

        else:
            self.TN += 1

    def print_result(self):

        precision = self.TP / (self.TP + self.FP + 1e-5)
        recall = self.TP / (self.TP + self.FN + 1e-5)

        print("TP:", self.TP)
        print("FP:", self.FP)
        print("FN:", self.FN)
        print("TN:", self.TN)

        print("precision:", round(precision,3))
        print("recall:", round(recall,3))