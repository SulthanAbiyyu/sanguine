"""Run one scikit-learn case and print the same JSON line that the Blood benchmark prints."""

import json
import sys
import time
import warnings

import numpy as np

import cases

MIN_RUNS, MAX_RUNS, MAX_OUTPUT = 5, 10_000, 256

warnings.filterwarnings("ignore")
name, budget_ns = sys.argv[1], int(sys.argv[2]) * 1_000_000
work = cases.REGISTRY[name].setup()
wall, output = [], []
if budget_ns:
    output = np.asarray(work(), dtype=float).ravel()
    started = time.perf_counter_ns()
    while len(wall) < MAX_RUNS and (len(wall) < MIN_RUNS or time.perf_counter_ns() - started < budget_ns):
        begin = time.perf_counter_ns()
        work()
        wall.append(time.perf_counter_ns() - begin)
picked = output[:: len(output) // MAX_OUTPUT + 1]
print(json.dumps({"wall_ns": wall, "output": [float(v) for v in picked]}))
