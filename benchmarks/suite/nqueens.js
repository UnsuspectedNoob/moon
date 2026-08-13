function validPlacement(board, row, col) {
    if (row <= 0) return true;
    for (let i = 0; i < row; i++) {
        const c = board[i];
        if (c === col) return false;
        const diff = Math.abs(c - col);
        if (diff === row - i) return false;
    }
    return true;
}

function solveNqueens(board, row, n) {
    if (row >= n) return 1;
    let total = 0;
    for (let col = 0; col < n; col++) {
        if (validPlacement(board, row, col)) {
            board[row] = col;
            const ways = solveNqueens(board, row + 1, n);
            total += ways;
        }
    }
    return total;
}

const n = 10;
const board = new Array(n).fill(0);
const solutions = solveNqueens(board, 0, n);
console.log(solutions);
