import numpy as np


def duplicate_remove(data: np.array) -> np.array:
    """Remove duplicate values from a numpy array."""
    print(type(data))
    return np.unique(data)



if __name__ == '__main__':
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    alpha_duplicate = ["Banana","apple","orange","apple","demo"]
    arr = np.array(arr)
    print("++++++++++Duplicate Remove number ++++++++")
    print(duplicate_remove(arr))

    print("++++++++++Duplicate Remove string++++++++")
    print(duplicate_remove(np.array(alpha_duplicate)))