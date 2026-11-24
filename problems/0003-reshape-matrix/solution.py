import numpy as np

def flattern(a: list[list[int|float]]) -> list[int|float]:
    d = []
    for item in a:
        d.extend(item)
    return d

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    reshaped_matrix = []
    main_index = 0
    if (new_shape[0] * new_shape[1]) != (len(a) * len(a[0])):
        return reshaped_matrix
        
    flat_a = flattern(a)
    for row in range(new_shape[0]):
        d = []
        for col in range(new_shape[1]):
            d.append(flat_a[main_index])
            main_index = main_index + 1
        reshaped_matrix.append(d)
    return reshaped_matrix