# MOON Empirical Benchmark Report

**Date Recorded:** 2026-08-05 18:02:34 UTC
**Test System Environment:**
- **Architecture:** x86_64 Linux (Kernel 6.x)
- **MOON Compiler/VM:** v1.0.0 (Direct-Threaded Computed `goto`, NaN-boxing, GCC 13 `-O3`)
- **CPython Interpreter:** v3.13.14 (Standard Interpreter)
- **PUC-Rio Lua:** v5.1.5 (Standard Bytecode VM)
- **Node.js:** v24.5.0 (V8 JIT Engine)

## 1. Wall-Clock Execution Time (Milliseconds)

| Workload Benchmark | MOON (ms) | CPython (ms) | Lua (ms) | Node.js (ms) | Speedup vs CPython | Relative to Lua |
|:---|---:|---:|---:|---:|---:|---:|
| Recursive Fibonacci (n=32) | 590.58 | 682.49 | 455.29 | 103.92 | **1.16x** | 1.30x |
| Sieve of Eratosthenes (n=100k) | 52.21 | 82.55 | 20.04 | 64.06 | **1.58x** | 2.61x |
| Binary Tree Alloc (depth=12) | 17.34 | 25.07 | 7.35 | 30.56 | **1.45x** | 2.36x |
| N-Queens Backtracking (n=10) | 165.24 | 181.12 | 142.56 | 37.39 | **1.10x** | 1.16x |
| Spectral Norm (n=300) | 15.89 | 53.99 | 20.32 | 30.50 | **3.40x** | 0.78x |
| **Geometric Mean** | — | — | — | — | **1.58x** | **1.49x** |

## 2. Peak Resident Set Size (RSS Memory Footprint in Megabytes)

| Workload Benchmark | MOON (MB) | CPython (MB) | Lua (MB) | Node.js (MB) | Memory Reduction vs CPython | Memory Reduction vs Node.js |
|:---|---:|---:|---:|---:|---:|---:|
| Recursive Fibonacci (n=32) | 8.48 MB | 9.43 MB | 9.43 MB | 55.05 MB | **-10.1%** | **-84.6%** |
| Sieve of Eratosthenes (n=100k) | 8.48 MB | 9.93 MB | 9.46 MB | 56.82 MB | **-14.6%** | **-85.1%** |
| Binary Tree Alloc (depth=12) | 8.49 MB | 10.28 MB | 9.44 MB | 50.30 MB | **-17.5%** | **-83.1%** |
| N-Queens Backtracking (n=10) | 8.49 MB | 9.45 MB | 9.46 MB | 55.75 MB | **-10.1%** | **-84.8%** |
| Spectral Norm (n=300) | 8.49 MB | 9.65 MB | 9.47 MB | 55.76 MB | **-12.0%** | **-84.8%** |
| **Average Reduction** | — | — | — | — | **-12.9%** | **-84.5%** |

