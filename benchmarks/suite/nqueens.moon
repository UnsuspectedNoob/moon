let valid placement (board: List, row: Number, col: Number):
  if row <= 1:
    give true
  end
  for i from 1 to row - 1:
    let c be board[i]
    if c is col:
      give false
    end
    let diff be c - col
    if diff < 0:
      set diff to 0 - diff
    end
    if diff is row - i:
      give false
    end
  end
  give true
end

let solve nqueens (board: List, row: Number, n: Number):
  if row > n:
    give 1
  end
  let total be 0
  for col from 1 to n:
    if valid placement (board, row, col):
      set board[row] to col
      let ways be solve nqueens (board, row + 1, n)
      update total + ways
    end
  end
  give total
end

let n be 10
let board be [ for i in 1 to n keep 0 ]
let solutions be solve nqueens (board, 1, n)
show solutions
