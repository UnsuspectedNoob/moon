function evalA(i, j) {
    const ij = i + j;
    return 1.0 / (ij * (ij + 1) / 2.0 + i + 1.0);
}

function evalATimesU(n, u, au) {
    for (let i = 0; i < n; i++) {
        let s = 0.0;
        for (let j = 0; j < n; j++) {
            s += evalA(i, j) * u[j];
        }
        au[i] = s;
    }
}

const n = 300;
const u = new Array(n).fill(1.0);
const v = new Array(n).fill(0.0);

evalATimesU(n, u, v);

let total = 0.0;
for (let i = 0; i < n; i++) {
    total += v[i];
}
console.log(total.toFixed(12));
