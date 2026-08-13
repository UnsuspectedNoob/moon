class TreeNode:
    def __init__(self, left, right, item):
        self.left = left
        self.right = right
        self.item = item

def make_tree(item, depth):
    if depth <= 0:
        return TreeNode(None, None, item)
    l = make_tree(2 * item - 1, depth - 1)
    r = make_tree(2 * item, depth - 1)
    return TreeNode(l, r, item)

def check_tree(node):
    if node.left is None:
        return node.item
    cl = check_tree(node.left)
    cr = check_tree(node.right)
    return node.item + cl - cr

max_depth = 12
root = make_tree(0, max_depth)
check = check_tree(root)
print(check)
