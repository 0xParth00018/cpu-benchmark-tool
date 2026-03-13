import time
import multiprocessing
import platform
import psutil


# Heavy CPU task
def heavy_task(n):
    total = 0
    for i in range(1, n):
        total += i * i
    return total


# Single Core Test
def run_single_core():
    start = time.time()

    heavy_task(5000000)

    end = time.time()
    time_taken = end - start

    score = 5000000 / time_taken
    return score, time_taken


# Multi Core Test
def run_multi_core():
    start = time.time()

    cpu_count = multiprocessing.cpu_count()
    processes = []

    for _ in range(cpu_count):
        p = multiprocessing.Process(target=heavy_task, args=(3000000,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    end = time.time()
    time_taken = end - start

    score = (cpu_count * 3000000) / time_taken
    return score


# Main Benchmark
def run_benchmark():

    cpu_name = platform.processor()   # ✅ FIXED HERE

    single_score, time_taken = run_single_core()
    multi_score = run_multi_core()

    return cpu_name, single_score, multi_score, time_taken
