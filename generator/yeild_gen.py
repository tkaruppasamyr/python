from typing import Iterator

def number_generator() -> Iterator[int]:
    for n in range(10000):
        yield n


numbers: Iterator[int] = number_generator()

print(f"first next : {next(numbers)}")
print(f"second next : {next(numbers)}")
print(f"third check 6000 in numbers :  {6000 in numbers}")
print(f"fourth next memory management checking : {next(numbers)}")
print(f"not in range check value : {-69 in numbers}")
print(f"mameroy mnagement confirmation throw error : {next(numbers)}")