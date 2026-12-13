def reshape_matrix(a, new_shape):
    rows, cols = new_shape

    # 1. flatten
    flat = [x for row in a for x in row]

    # 2. check the shape is legal
    if rows * cols != len(flat):
        return []

    # 3. cut into rows of length `cols`
    return [flat[i * cols:(i + 1) * cols] for i in range(rows)]