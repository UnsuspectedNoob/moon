class TreeNode {
    constructor(left, right, item) {
        this.left = left;
        this.right = right;
        this.item = item;
    }
}

function makeTree(item, depth) {
    if (depth <= 0) return new TreeNode(null, null, item);
    const l = makeTree(2 * item - 1, depth - 1);
    const r = makeTree(2 * item, depth - 1);
    return new TreeNode(l, r, item);
}

function checkTree(node) {
    if (node.left === null) return node.item;
    const cl = checkTree(node.left);
    const cr = checkTree(node.right);
    return node.item + cl - cr;
}

const max_depth = 12;
const root = makeTree(0, max_depth);
const check = checkTree(root);
console.log(check);
