local function eval_A(i, j)
    local ij = i + j
    return 1.0 / (ij * (ij + 1) / 2.0 + i + 1.0)
end

local function eval_A_times_u(n, u, au)
    for i = 1, n do
        local s = 0.0
        for j = 1, n do
            s = s + eval_A(i - 1, j - 1) * u[j]
        end
        au[i] = s
    end
end

local n = 300
local u = {}
local v = {}
for i = 1, n do
    u[i] = 1.0
    v[i] = 0.0
end

eval_A_times_u(n, u, v)

local total = 0.0
for i = 1, n do
    total = total + v[i]
end
print(string.format("%.12f", total))
