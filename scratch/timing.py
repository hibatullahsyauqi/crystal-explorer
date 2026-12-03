import time
import numpy as np

xs = list(range(1_000_000))
t = time.perf_counter()
ys = [x * 2.0 for x in xs]
print("python:", time.perf_counter() - t)

arr = np.arange(1_000_000)
t = time.perf_counter()
ys2 = arr * 2.0
print("numpy: ", time.perf_counter() - t)
