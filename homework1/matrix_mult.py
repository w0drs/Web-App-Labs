def matrix_mult():
    n = int(input())

    A = []
    for _ in range(n):
        row = list(map(int, input().split()))
        A.append(row)

    B = []
    for _ in range(n):
        row = list(map(int, input().split()))
        B.append(row)

    C = [[0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]

    for i in range(n):
        print(' '.join(map(str, C[i])))


matrix_mult()