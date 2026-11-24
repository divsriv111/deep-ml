def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    if not matrix or not matrix[0]:
        return []
    
    for row_idx in range(len(matrix)):
         for col_idx in range(len(matrix[0])):
            matrix[row_idx][col_idx] = matrix[row_idx][col_idx] * scalar
    return matrix