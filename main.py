import argparse
import cProfile
import csv
import platform
import pstats
import timeit
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

LIMIT = 8000
ROOT = Path(__file__).resolve().parent


def baseline(data):
    total = 0
    count = 0
    for value in data:
        value = int(value)
        total += value
        if value > LIMIT:
            count += 1
    return total, total / len(data), count


def optimized(data):
    total = int(data.sum(dtype=np.int64))
    return total, total / len(data), int(np.count_nonzero(data > LIMIT))


def scaled(data, scheduler):
    import dask
    total, count = dask.compute(data.sum(dtype=np.int64), (data > LIMIT).sum(), scheduler=scheduler)
    return int(total), int(total) / len(data), int(count)


def measure(function, expected):
    assert function() == expected
    return min(timeit.repeat(function, number=1, repeat=3))


def run(skip_dask=False):
    rng = np.random.default_rng(42)
    rows = []
    for size in (1_000_000, 20_000_000):
        data = rng.integers(0, 10001, size=size, dtype=np.int32)
        expected = baseline(data)
        if size == 1_000_000:
            profiler = cProfile.Profile()
            profiler.runcall(baseline, data)
            with (ROOT / 'profile.txt').open('w') as file:
                pstats.Stats(profiler, stream=file).sort_stats('cumulative').print_stats(15)
        methods = [('Python', lambda: baseline(data)), ('NumPy', lambda: optimized(data))]
        if not skip_dask and size == 20_000_000:
            import dask.array as da
            chunks = da.from_array(data, chunks=1_000_000)
            methods.extend([('Dask single-threaded', lambda: scaled(chunks, 'single-threaded')), ('Dask threaded', lambda: scaled(chunks, 'threads'))])
        base_time = None
        for name, function in methods:
            elapsed = measure(function, expected)
            if base_time is None:
                base_time = elapsed
            rows.append((name, size, elapsed, base_time / elapsed))
            print(f'{name}: {size:,} records, {elapsed:.6f} s, {base_time / elapsed:.2f}x')
    with (ROOT / 'results.csv').open('w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Method', 'Records', 'Seconds', 'Speedup'])
        writer.writerows(rows)
    labels = [f'{name}\n{size:,}' for name, size, _, _ in rows]
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(labels, [row[3] for row in rows])
    ax.bar_label(bars, fmt='%.1fx')
    ax.set_ylabel('Speedup relative to Python')
    ax.set_title('Network traffic analysis benchmark')
    ax.tick_params(axis='x', labelsize=8)
    ax.margins(y=0.15)
    fig.tight_layout()
    fig.savefig(ROOT / 'speedup.png', dpi=150)
    plt.close(fig)
    lines = ['# Network Traffic Analysis: Optimization and Scaling', '', '## Goal', '', 'The goal is to compare Python, NumPy and Dask when processing network traffic records. The data is synthetic and does not come from a real telecom company.', '', '## Method', '', 'Each record contains a traffic volume in bytes. The program calculates total traffic, average traffic and the number of records above 8000 bytes. The Python version uses a loop. NumPy uses array operations. Dask splits the larger array into chunks of one million records.', '', '## Profiling', '', 'The cProfile output is saved in profile.txt. The Python loop is the main bottleneck. NumPy avoids processing each record in a Python loop.', '', '## Results', '', f'Environment: {platform.platform()}, Python {platform.python_version()}, NumPy {np.__version__}.', '', 'The table shows the minimum of three runs. Data generation and Dask array construction are excluded. Every method is checked against the Python result.', '', '| Method | Records | Time (s) | Speedup |', '|---|---:|---:|---:|']
    lines.extend(f'| {name} | {size:,} | {elapsed:.6f} | {speed:.2f}x |' for name, size, elapsed, speed in rows)
    lines.extend(['', '![Speedup](speedup.png)', '', '## Conclusion', '', f'NumPy achieved {rows[1][3]:.2f}x speedup on one million records. The 5x target was {"met" if rows[1][3] >= 5 else "not met"} in this run.'])
    if skip_dask:
        lines.append('Dask was not available in the test environment. Its results are pending. Run the full benchmark to complete this section.')
    else:
        single, threaded = rows[-2], rows[-1]
        lines.append(f'Dask processed 20 million records using chunks. Threaded Dask achieved {threaded[3]:.2f}x speedup over Python and {single[2] / threaded[2]:.2f}x over single-threaded Dask. Chunk scheduling adds overhead, so Dask is not always faster than NumPy. This experiment uses an in-memory array, not a distributed cluster.')
    lines.extend(['', '## How to run', '', '```bash', 'python -m pip install -r requirements.txt', 'python main.py', '```', '', 'The program updates the table, graph and profiling output automatically.', '', '## AI usage', '', 'ChatGPT was used to explain the assignment, suggest the project topic and generate the initial implementation and report.', '', 'User prompts (English translations):', '', '- What do I need to do?', '- Let us do it in English without comments in the code.', ''])
    (ROOT / 'README.md').write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--skip-dask', action='store_true')
    run(parser.parse_args().skip_dask)
