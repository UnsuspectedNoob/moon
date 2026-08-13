def eval_A(i, j):
    ij = i + j
    return 1.0 / (ij * (ij + 1) / 2.0 + i + 1.0)

def eval_A_times_u(n, u, au):
    for i in range(n):
        s = 0.0
        for j in range(n):
            s += eval_A(i, j) * u[j]
        au[i] = s

n = 300
u = [1.0] * n
v = [0.0] * n

eval_A_times_u(n, u, v)

total = sum(v)
print(f"{total:.12f}")
