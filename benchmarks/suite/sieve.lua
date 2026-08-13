local function primes_up_to(n)
    local prime = {}
    for i = 1, n do
        prime[i] = true
    end
    prime[1] = false
    local p = 2
    while p * p <= n do
        if prime[p] then
            for i = p * p, n, p do
                prime[i] = false
            end
        end
        p = p + 1
    end
    local count = 0
    for i = 1, n do
        if prime[i] then
            count = count + 1
        end
    end
    return count
end

local res = primes_up_to(100000)
print(res)
