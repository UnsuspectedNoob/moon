function primesUpTo(n) {
    const prime = new Array(n + 1).fill(true);
    prime[0] = prime[1] = false;
    let p = 2;
    while (p * p <= n) {
        if (prime[p]) {
            for (let i = p * p; i <= n; i += p) {
                prime[i] = false;
            }
        }
        p += 1;
    }
    let count = 0;
    for (let i = 1; i <= n; i++) {
        if (prime[i]) count += 1;
    }
    return count;
}

const res = primesUpTo(100000);
console.log(res);
