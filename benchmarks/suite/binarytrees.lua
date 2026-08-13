local function make_tree(item, depth)
    if depth <= 0 then
        return { item = item, left = nil, right = nil }
    end
    local l = make_tree(2 * item - 1, depth - 1)
    local r = make_tree(2 * item, depth - 1)
    return { item = item, left = l, right = r }
end

local function check_tree(node)
    if node.left == nil then
        return node.item
    end
    local cl = check_tree(node.left)
    local cr = check_tree(node.right)
    return node.item + cl - cr
end

local max_depth = 12
local root = make_tree(0, max_depth)
local check = check_tree(root)
print(check)
