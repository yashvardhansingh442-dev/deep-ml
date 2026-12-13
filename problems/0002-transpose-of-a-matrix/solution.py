def transpose_matrix(a):
    if not a:
        return []
    m, n = len(a), len(a[0])
    return [[a[i][j] for i in range(m)] for j in range(n)]