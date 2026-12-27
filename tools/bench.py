"""Benchmark sanguine against scikit-learn and write one Markdown report per case.

usage: bench.py run CASE... [--parity-only]
       bench.py run --all [--parity-only] [--offline] [--shard 2/4]
       bench.py parse [CASE...]    print the reports as JSON
       bench.py index              rebuild docs/benchmarks/README.md

Each case exists twice under the same name: in bench/<module>.blood and tools/cases/<module>.py.
Both build the same data from the same seed. Every program runs once with a zero budget, which
does the setup only, and once timed. CPU, cycles and instructions are the difference between the
two, divided by the number of runs of the measured call.
"""

import argparse
import datetime
import json
import os
import platform
import re
import statistics
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cases
import downloads

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "docs/benchmarks"
BINARY = ROOT / ".build/bench"
SCHEMA = "sanguine-bench/v1"
BUDGET_MS = 300
SINGLE_THREAD = {k: "1" for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS")}
COLUMNS = [
    "impl", "runs", "wall_ms_median", "wall_ms_min", "wall_ms_p95", "cpu_ms", "cpu_util_pct",
    "minstructions", "mcycles", "peak_rss_mib", "work_rss_mib",
]
LOWER_IS_BETTER = ["wall_ms_median", "cpu_ms", "minstructions", "peak_rss_mib", "work_rss_mib"]


def execute(command, extra_env):
    """Run a command and return (stdout JSON, cpu seconds, peak RSS, instructions, cycles)."""
    darwin = platform.system() == "Darwin"
    full = ["/usr/bin/time", "-l", *command] if darwin else command
    child = subprocess.Popen(
        full, cwd=ROOT, env={**os.environ, **extra_env}, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
    )
    out, err = child.stdout.read(), child.stderr.read()
    _, status, usage = os.wait4(child.pid, 0)
    child.returncode = os.waitstatus_to_exitcode(status)
    if child.returncode:
        sys.exit(f"bench: {' '.join(map(str, command))} failed\n{err}")
    cpu = usage.ru_utime + usage.ru_stime
    counter = lambda label: int(found[1]) if (found := re.search(rf"(\d+)\s+{label}", err)) else None
    rss = counter("maximum resident set size") if darwin else usage.ru_maxrss * 1024
    return json.loads(out.splitlines()[-1]), cpu, rss, counter("instructions retired"), counter("cycles elapsed")


def measure(impl, command, extra_env, setup):
    _, cpu0, rss0, ins0, cyc0 = setup
    result, cpu1, rss1, ins1, cyc1 = execute([*command, str(BUDGET_MS)], extra_env)
    wall = sorted(t / 1e6 for t in result["wall_ns"])
    calls = len(wall) + 1  # one untimed warm-up
    per_call = lambda a, b, scale: None if a is None else max(b - a, 0) / calls / scale
    cpu_ms = per_call(cpu0, cpu1, 1e-3)
    mean = statistics.fmean(wall)
    row = {
        "impl": impl,
        "runs": len(wall),
        "wall_ms_median": statistics.median(wall),
        "wall_ms_min": wall[0],
        "wall_ms_p95": wall[min(len(wall) - 1, int(len(wall) * 0.95))],
        "cpu_ms": cpu_ms,
        "cpu_util_pct": 100 * cpu_ms / mean if mean else None,
        "minstructions": per_call(ins0, ins1, 1e6),
        "mcycles": per_call(cyc0, cyc1, 1e6),
        "peak_rss_mib": rss1 / 2**20,
        "work_rss_mib": max(rss1 - rss0, 0) / 2**20,
    }
    return row, result


def parity(ours, reference):
    if len(ours) != len(reference):
        return float("inf"), float("inf")
    absolute = relative = 0.0
    for a, b in zip(ours, reference):
        if a == b or (a != a and b != b):
            continue
        gap = abs(a - b)
        absolute = max(absolute, gap if gap == gap else float("inf"))
        relative = max(relative, gap / max(abs(b), 1.0) if gap == gap else float("inf"))
    return absolute, relative


def number(value):
    if value is None:
        return "n/a"
    return str(value) if isinstance(value, (int, str)) else f"{value:.6g}"


def table(columns, rows):
    lines = ["| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
    return lines + ["| " + " | ".join(number(r[c]) for c in columns) + " |" for r in rows]


def machine():
    chip = platform.processor() or platform.machine()
    if platform.system() == "Darwin":
        chip = subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip()
    return f"{chip}, {os.cpu_count()} cores, {platform.system()} {platform.release()}"


def versions():
    import numpy
    import sklearn

    blood = subprocess.check_output(["blood", "--version"], text=True).split()[1]
    return blood, sklearn.__version__, numpy.__version__


def write_report(case, rows, ours, errors):
    blood, sk, np = versions()
    front = {
        "schema": SCHEMA,
        "case": case.name,
        "module": case.module,
        "features": ", ".join(case.features) or "none",
        "workload": case.workload,
        "date": datetime.date.today().isoformat(),
        "machine": machine(),
        "blood": blood,
        "scikit_learn": sk,
        "numpy": np,
        "tolerance": case.tolerance,
        "max_abs_error": f"{errors[0]:.3g}",
        "max_rel_error": f"{errors[1]:.3g}",
        "heap_allocs_per_run": ours["heap_allocs"],
        "heap_bytes_per_run": ours["heap_bytes"],
    }
    base = rows[0]
    ratios = [
        {
            "metric": metric,
            **{
                f"{r['impl']}_over_sanguine": r[metric] / base[metric] if r[metric] is not None and base[metric] else None
                for r in rows[1:]
            },
        }
        for metric in LOWER_IS_BETTER
    ]
    text = ["---", *(f"{k}: {v}" for k, v in front.items()), "---", "", f"# {case.name}", "", case.workload, ""]
    text += ["## Results", "", *table(COLUMNS, rows), ""]
    text += ["## Ratios", "", "Above 1 means sanguine used less.", "", *table(list(ratios[0]), ratios)]
    path = REPORTS / case.module / f"{case.name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(text) + "\n")


def cell(value):
    try:
        return float(value)
    except ValueError:
        return None if value == "n/a" else value


def parse(path):
    """Read one report back into a dict: front matter fields, `results` and `ratios`."""
    _, front, body = path.read_text().split("---\n", 2)
    report = dict(line.split(": ", 1) for line in front.splitlines())
    for section in ("Results", "Ratios"):
        block = body.split(f"## {section}\n", 1)[1].split("\n## ", 1)[0]
        grid = [[c.strip() for c in line.strip("|").split("|")] for line in block.splitlines() if line.startswith("|")]
        report[section.lower()] = [dict(zip(grid[0], map(cell, row))) for row in grid[2:]]
    return report


def reports():
    return [parse(p) for p in sorted(REPORTS.rglob("*.md")) if p.name != "README.md"]


def write_index():
    rows = []
    for r in reports():
        ours, default, single = r["results"]
        rows.append({
            "module": r["module"],
            "case": f"[{r['case']}]({r['module']}/{r['case']}.md)",
            "sanguine_ms": ours["wall_ms_median"],
            "sklearn_ms": default["wall_ms_median"],
            "speedup": default["wall_ms_median"] / ours["wall_ms_median"],
            "speedup_1t": single["wall_ms_median"] / ours["wall_ms_median"],
            "rss_ratio": default["peak_rss_mib"] / ours["peak_rss_mib"],
            "max_rel_error": r["max_rel_error"],
        })
    text = [
        "# Benchmarks", "",
        "Generated by `tools/bench.py`. Do not edit. `python tools/bench.py parse` prints every report as JSON.", "",
        "`speedup` compares with scikit-learn's default threading and `speedup_1t` with one thread. "
        "Above 1 means sanguine is faster. sanguine uses all cores where that helps, also in cases where scikit-learn's default is one core. The reports list the CPU time of both.", "",
        "`rss_ratio` compares whole processes, so scikit-learn's side includes Python and NumPy.", "",
    ]
    if rows:
        text += table(list(rows[0]), rows)
    REPORTS.mkdir(parents=True, exist_ok=True)
    (REPORTS / "README.md").write_text("\n".join(text) + "\n")


def outputs(name):
    """What both sides compute, without timing. Single-threaded, as many cases run at once."""
    python = [sys.executable, str(ROOT / "tools/run_case.py"), name, "1"]
    return execute([str(BINARY), name, "1"], {})[0], execute(python, SINGLE_THREAD)[0]


def check_all(names):
    """Compares the outputs of many cases at the same time."""
    failed = 0
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        for name, (ours, theirs) in zip(names, pool.map(outputs, names)):
            case = cases.REGISTRY[name]
            error = parity(ours["output"], theirs["output"])[1]
            ok = error <= case.tolerance
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name} max_rel_error={error:.3g} tolerance={case.tolerance}", flush=True)
    print(f"{len(names) - failed} of {len(names)} cases match", flush=True)
    return failed == 0


def run(names, parity_only):
    BINARY.parent.mkdir(exist_ok=True)
    downloads.ensure({f for name in names for f in cases.REGISTRY[name].downloads})
    subprocess.run(["blood", "build", "bench.main", "-o", str(BINARY)], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    if parity_only:
        return check_all(names)
    failed = []
    for name in names:
        case = cases.REGISTRY[name]
        python = [sys.executable, str(ROOT / "tools/run_case.py"), name]
        programs = [
            ("sanguine", [str(BINARY), name], {}),
            ("sklearn", python, {}),
            ("sklearn_1t", python, SINGLE_THREAD),
        ]
        if case.downloads:
            execute([*python, "0"], {})  # Fills scikit-learn's cache, which two programs cannot do at once.
        # Setup runs report no wall time, so they can share the machine. Timed runs never do.
        with ThreadPoolExecutor(len(programs)) as pool:
            setups = list(pool.map(lambda p: execute([*p[1], "0"], p[2]), programs))
        (mine, ours), (default, theirs), (single, _) = [measure(*p, s) for p, s in zip(programs, setups)]
        rows = [mine, default, single]
        errors = parity(ours["output"], theirs["output"])
        ok = errors[1] <= case.tolerance
        speedup = rows[1]["wall_ms_median"] / rows[0]["wall_ms_median"]
        detail = f"max_rel_error={errors[1]:.3g} tolerance={case.tolerance} speedup={speedup:.2f}x"
        print(f"{'ok  ' if ok else 'FAIL'} {name} {detail}", flush=True)
        if not ok:
            failed.append(name)
        else:
            write_report(case, rows, ours, errors)
    write_index()
    return not failed


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("verb", choices=["run", "parse", "index"])
    parser.add_argument("names", nargs="*")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--parity-only", action="store_true")
    parser.add_argument("--offline", action="store_true", help="with --all: leave out cases that need a download")
    parser.add_argument("--shard", default="1/1", help="with --all: which part of the cases to run, such as 2/4")
    args = parser.parse_args()
    if unknown := [n for n in args.names if n not in cases.REGISTRY]:
        sys.exit(f"bench: no case named {', '.join(unknown)}")
    if args.verb == "parse":
        print(json.dumps([r for r in reports() if not args.names or r["case"] in args.names], indent=2))
    elif args.verb == "index":
        write_index()
    else:
        part, parts = map(int, args.shard.split("/"))
        every = [n for n, c in cases.REGISTRY.items() if not (args.offline and c.downloads)]
        names = every[part - 1 :: parts] if args.all else args.names
        if not names:
            sys.exit("bench: name at least one case, or pass --all")
        sys.exit(not run(names, args.parity_only))


main()
