# Network Traffic Analysis: Optimization and Scaling

## Goal

The goal is to compare Python, NumPy and Dask when processing network traffic records. The data is synthetic and does not come from a real telecom company.

## Method

Each record contains a traffic volume in bytes. The program calculates total traffic, average traffic and the number of records above 8000 bytes. The Python version uses a loop. NumPy uses array operations. Dask splits the larger array into chunks of one million records.

## Profiling

The cProfile output is saved in profile.txt. The Python loop is the main bottleneck. NumPy avoids processing each record in a Python loop.

## Results

Environment: macOS-26.6.2-arm64-arm-64bit, Python 3.12.0, NumPy 1.26.4.

The table shows the minimum of three runs. Data generation and Dask array construction are excluded. Every method is checked against the Python result.

| Method | Records | Time (s) | Speedup |
|---|---:|---:|---:|
| Python | 1,000,000 | 0.090853 | 1.00x |
| NumPy | 1,000,000 | 0.000300 | 302.55x |
| Python | 20,000,000 | 1.803655 | 1.00x |
| NumPy | 20,000,000 | 0.008472 | 212.90x |
| Dask single-threaded | 20,000,000 | 0.014930 | 120.81x |
| Dask threaded | 20,000,000 | 0.008423 | 214.14x |

![Speedup](speedup.png)

## Conclusion

NumPy achieved 302.55x speedup on one million records. The 5x target was met in this run.
Dask processed 20 million records using chunks. Threaded Dask achieved 214.14x speedup over Python and 1.77x over single-threaded Dask. Chunk scheduling adds overhead, so Dask is not always faster than NumPy. This experiment uses an in-memory array, not a distributed cluster.

## How to run

```bash
python -m pip install -r requirements.txt
python main.py
```

The program updates the table, graph and profiling output automatically.

## AI usage

ChatGPT was used to explain the assignment, suggest the project topic and generate the initial implementation and report.

User prompts (English translations):

- What do I need to do?
- Let us do it in English without comments in the code.
