def primes_up_to(n):
    prime = [True] * (n + 1)
    prime[0] = prime[1] = False
    p = 2
    while p * p <= n:
        if prime[p]:
            for i in range(p * p, n + 1, p):
                prime[i] = False
        p += 1
    count = 0
    for i in range(1, n + 1):
        if prime[i]:
            count += 1
    return count

res = primes_up_to(100000)
print(res)
