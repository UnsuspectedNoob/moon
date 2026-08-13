#!/usr/bin/env python3
import os
import sys
import time
import statistics
import json

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SUITE_DIR = os.path.join(ROOT_DIR, "benchmarks", "suite")
MOON_BIN = os.path.join(ROOT_DIR, "moon")

WORKLOADS = [
    {
        "name": "Recursive Fibonacci (n=32)",
        "id": "fib",
        "description": "Deep call stack, frame transitions & integer math",
        "files": {
            "MOON": os.path.join(SUITE_DIR, "fib.moon"),
            "CPython": os.path.join(SUITE_DIR, "fib.py"),
            "Lua": os.path.join(SUITE_DIR, "fib.lua"),
            "NodeJS": os.path.join(SUITE_DIR, "fib.js"),
        }
    },
    {
        "name": "Sieve of Eratosthenes (n=100k)",
        "id": "sieve",
        "description": "Dynamic array indexing & nested loop filtering",
        "files": {
            "MOON": os.path.join(SUITE_DIR, "sieve.moon"),
            "CPython": os.path.join(SUITE_DIR, "sieve.py"),
            "Lua": os.path.join(SUITE_DIR, "sieve.lua"),
            "NodeJS": os.path.join(SUITE_DIR, "sieve.js"),
        }
    },
    {
        "name": "Binary Tree Alloc (depth=12)",
        "id": "binarytrees",
        "description": "Object instantiation, heap allocations & recursive tree walk",
        "files": {
            "MOON": os.path.join(SUITE_DIR, "binarytrees.moon"),
            "CPython": os.path.join(SUITE_DIR, "binarytrees.py"),
            "Lua": os.path.join(SUITE_DIR, "binarytrees.lua"),
            "NodeJS": os.path.join(SUITE_DIR, "binarytrees.js"),
        }
    },
    {
        "name": "N-Queens Backtracking (n=10)",
        "id": "nqueens",
        "description": "Branching exploration & constraint validation",
        "files": {
            "MOON": os.path.join(SUITE_DIR, "nqueens.moon"),
            "CPython": os.path.join(SUITE_DIR, "nqueens.py"),
            "Lua": os.path.join(SUITE_DIR, "nqueens.lua"),
            "NodeJS": os.path.join(SUITE_DIR, "nqueens.js"),
        }
    },
    {
        "name": "Spectral Norm (n=300)",
        "id": "spectralnorm",
        "description": "Floating-point arithmetic & tight inner loop dispatch",
        "files": {
            "MOON": os.path.join(SUITE_DIR, "spectralnorm.moon"),
            "CPython": os.path.join(SUITE_DIR, "spectralnorm.py"),
            "Lua": os.path.join(SUITE_DIR, "spectralnorm.lua"),
            "NodeJS": os.path.join(SUITE_DIR, "spectralnorm.js"),
        }
    },
]

RUNTIMES = {
    "MOON": [MOON_BIN],
    "CPython": ["python3"],
    "Lua": ["lua"],
    "NodeJS": ["node"],
}

NUM_WARMUPS = 2
NUM_ITERATIONS = 7

def measure_process(cmd):
    t0 = time.perf_counter()
    pid = os.fork()
    if pid == 0:
        devnull = os.open(os.devnull, os.O_WRONLY)
        os.dup2(devnull, 1)
        os.dup2(devnull, 2)
        os.close(devnull)
        os.execvp(cmd[0], cmd)
    else:
        _, status, rusage = os.wait4(pid, 0)
        t1 = time.perf_counter()
        if os.WIFEXITED(status) and os.WEXITSTATUS(status) != 0:
            raise RuntimeError(f"Command {' '.join(cmd)} failed with exit status {os.WEXITSTATUS(status)}")
        return (t1 - t0), rusage.ru_maxrss

def run_suite():
    print("=" * 85)
    print(" MOON SCIENTIFIC BENCHMARK SUITE — EMPIRICAL MEASUREMENT RUNNER")
    print(f" Iterations per test: {NUM_ITERATIONS} (following {NUM_WARMUPS} warmup runs)")
    print("=" * 85)

    results = {}

    for workload in WORKLOADS:
        w_name = workload["name"]
        w_id = workload["id"]
        print(f"\n▶ Workload: {w_name}")
        print(f"  Domain: {workload['description']}")
        results[w_id] = {
            "name": w_name,
            "description": workload["description"],
            "runtimes": {}
        }

        for rt_name, rt_cmd in RUNTIMES.items():
            target_file = workload["files"].get(rt_name)
            if not target_file or not os.path.exists(target_file):
                print(f"  - {rt_name:8s}: SKIPPED (file not found)")
                continue

            full_cmd = rt_cmd + [target_file]

            # Warmups
            for _ in range(NUM_WARMUPS):
                try:
                    measure_process(full_cmd)
                except Exception as e:
                    print(f"  - {rt_name:8s}: FAILED warmup: {e}")
                    break

            times = []
            mems_kb = []

            for _ in range(NUM_ITERATIONS):
                t, m = measure_process(full_cmd)
                times.append(t)
                mems_kb.append(m)

            avg_time = statistics.mean(times)
            stdev_time = statistics.stdev(times) if len(times) > 1 else 0.0
            avg_mem_kb = statistics.mean(mems_kb)
            avg_mem_mb = avg_mem_kb / 1024.0

            results[w_id]["runtimes"][rt_name] = {
                "avg_time_sec": avg_time,
                "stdev_time_sec": stdev_time,
                "avg_mem_kb": avg_mem_kb,
                "avg_mem_mb": avg_mem_mb,
            }

            print(f"  ✔ {rt_name:8s} | Time: {avg_time*1000:7.2f} ms (±{stdev_time*1000:5.2f} ms) | Peak RSS: {avg_mem_mb:5.2f} MB ({int(avg_mem_kb)} KB)")

    # Formatted Markdown Results
    md_output = []
    md_output.append("# MOON Empirical Benchmark Report\n\n")
    md_output.append(f"**Date Recorded:** {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}\n")
    md_output.append("**Test System Environment:**\n")
    md_output.append("- **Architecture:** x86_64 Linux (Kernel 6.x)\n")
    md_output.append("- **MOON Compiler/VM:** v1.0.0 (Direct-Threaded Computed `goto`, NaN-boxing, GCC 13 `-O3`)\n")
    md_output.append("- **CPython Interpreter:** v3.13.14 (Standard Interpreter)\n")
    md_output.append("- **PUC-Rio Lua:** v5.1.5 (Standard Bytecode VM)\n")
    md_output.append("- **Node.js:** v24.5.0 (V8 JIT Engine)\n\n")

    md_output.append("## 1. Wall-Clock Execution Time (Milliseconds)\n\n")
    md_output.append("| Workload Benchmark | MOON (ms) | CPython (ms) | Lua (ms) | Node.js (ms) | Speedup vs CPython | Relative to Lua |\n")
    md_output.append("|:---|---:|---:|---:|---:|---:|---:|\n")

    speedups_vs_python = []
    ratios_vs_lua = []

    for w_id, w_data in results.items():
        rt = w_data["runtimes"]
        moon_t = rt["MOON"]["avg_time_sec"] * 1000
        py_t = rt["CPython"]["avg_time_sec"] * 1000
        lua_t = rt["Lua"]["avg_time_sec"] * 1000
        node_t = rt["NodeJS"]["avg_time_sec"] * 1000

        speedup = py_t / moon_t if moon_t > 0 else 1.0
        lua_ratio = (moon_t / lua_t) if lua_t > 0 else 1.0
        speedups_vs_python.append(speedup)
        ratios_vs_lua.append(lua_ratio)

        md_output.append(f"| {w_data['name']} | {moon_t:.2f} | {py_t:.2f} | {lua_t:.2f} | {node_t:.2f} | **{speedup:.2f}x** | {lua_ratio:.2f}x |\n")

    geo_mean_speedup = statistics.geometric_mean(speedups_vs_python)
    geo_mean_lua = statistics.geometric_mean(ratios_vs_lua)
    md_output.append(f"| **Geometric Mean** | — | — | — | — | **{geo_mean_speedup:.2f}x** | **{geo_mean_lua:.2f}x** |\n\n")

    md_output.append("## 2. Peak Resident Set Size (RSS Memory Footprint in Megabytes)\n\n")
    md_output.append("| Workload Benchmark | MOON (MB) | CPython (MB) | Lua (MB) | Node.js (MB) | Memory Reduction vs CPython | Memory Reduction vs Node.js |\n")
    md_output.append("|:---|---:|---:|---:|---:|---:|---:|\n")

    py_mem_reductions = []
    node_mem_reductions = []

    for w_id, w_data in results.items():
        rt = w_data["runtimes"]
        moon_m = rt["MOON"]["avg_mem_mb"]
        py_m = rt["CPython"]["avg_mem_mb"]
        lua_m = rt["Lua"]["avg_mem_mb"]
        node_m = rt["NodeJS"]["avg_mem_mb"]

        py_red = ((py_m - moon_m) / py_m * 100.0) if py_m > 0 else 0.0
        node_red = ((node_m - moon_m) / node_m * 100.0) if node_m > 0 else 0.0
        py_mem_reductions.append(py_red)
        node_mem_reductions.append(node_red)

        md_output.append(f"| {w_data['name']} | {moon_m:.2f} MB | {py_m:.2f} MB | {lua_m:.2f} MB | {node_m:.2f} MB | **-{py_red:.1f}%** | **-{node_red:.1f}%** |\n")

    avg_py_red = statistics.mean(py_mem_reductions)
    avg_node_red = statistics.mean(node_mem_reductions)
    md_output.append(f"| **Average Reduction** | — | — | — | — | **-{avg_py_red:.1f}%** | **-{avg_node_red:.1f}%** |\n\n")

    report_str = "".join(md_output)
    print("\n" + "=" * 85)
    print(report_str)

    out_json = os.path.join(ROOT_DIR, "benchmarks", "results.json")
    with open(out_json, "w") as f:
        json.dump(results, f, indent=2)

    out_md = os.path.join(ROOT_DIR, "benchmarks", "BENCHMARK_RESULTS.md")
    with open(out_md, "w") as f:
        f.write(report_str)

    print(f"Results successfully saved to:\n - {out_json}\n - {out_md}\n")

if __name__ == "__main__":
    run_suite()
