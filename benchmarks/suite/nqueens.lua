local function valid_placement(board, row, col)
    if row <= 1 then
        return true
    end
    for i = 1, row - 1 do
        local c = board[i]
        if c == col then
            return false
        end
        local diff = math.abs(c - col)
        if diff == row - i then
            return false
        end
    end
    return true
end

local function solve_nqueens(board, row, n)
    if row > n then
        return 1
    end
    local total = 0
    for col = 1, n do
        if valid_placement(board, row, col) then
            board[row] = col
            local ways = solve_nqueens(board, row + 1, n)
            total = total + ways
        end
    end
    return total
end

local n = 10
local board = {}
for i = 1, n do board[i] = 0 end
local solutions = solve_nqueens(board, 1, n)
print(solutions)
