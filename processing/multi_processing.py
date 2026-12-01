import time
import os
from typing import Any, Callable, List, Optional, Tuple
from multiprocessing import Pool


def expensive_function(n:int)-> int:
    for _ in range(100_000):
        n *= 2
    return n

def single_process(numbers: List[int]) -> List[int]:
    return [expensive_function(n) for n in numbers]

def multi_pro(numbers:List[int])->List[int]:
    with Pool() as pool:
        return pool.map(expensive_function, numbers)
        
def get_time(func: Callable[..., Any],*args: Any) -> float:
    start: float = time.perf_counter()
    func(*args)
    total_time: float = time.perf_counter() - start
    print(f"{func.__name__}: {total_time:.3f} s")
    return total_time


def main() -> None:
    print(f" cpu count: {os.cpu_count()}")
    numbers:list[int] = list(range(1, 21))
    # assert single_process(numbers) == multi_pro(numbers)

    # ------ single-process benchmark ---------------
    single_time: float = get_time(single_process, numbers)

    #------- multiple time ---------------

    multi_time: float = get_time(multi_pro, numbers)

    print(f'Speed up: {single_time/multi_time:.2f}x')

if __name__ == "__main__":
    main()