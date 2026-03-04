import matplotlib.pyplot as plt

def plot_results(baseline, two_stage, adaptive):

    labels = ["Baseline", "Two-stage", "Adaptive"]
    values = [baseline, two_stage, adaptive]

    plt.bar(labels, values)

    plt.ylabel("Throughput (images/sec)")
    plt.title("Inspection Throughput Comparison")

    plt.savefig("results/throughput_comparison.png")

    plt.show()