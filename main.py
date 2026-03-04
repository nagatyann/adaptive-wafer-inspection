from benchmark import run_baseline, run_two_stage, run_adaptive
from visualization.plot_results import plot_results

print("Running benchmark...")

baseline = run_baseline()
two_stage = run_two_stage()
adaptive = run_adaptive()

print("Baseline:", baseline)
print("Two-stage:", two_stage)
print("Adaptive:", adaptive)

plot_results(baseline, two_stage, adaptive)