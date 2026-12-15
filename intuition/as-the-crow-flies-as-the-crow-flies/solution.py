def distance(a, b):
    total = 0
    for i in range(len(a)):
        diff = b[i] - a[i]
        total += diff ** 2
    return total ** 0.5