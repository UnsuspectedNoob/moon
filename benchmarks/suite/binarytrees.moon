type TreeNode:
  left,
  right,
  item
end

let make tree (item: Number, depth: Number):
  if depth <= 0:
    let leaf be TreeNode with left: nil, right: nil, item: item
    end
    give leaf
  end
  let l be make tree (2 * item - 1, depth - 1)
  let r be make tree (2 * item, depth - 1)
  let node be TreeNode with left: l, right: r, item: item
  end
  give node
end

let check tree (node: TreeNode):
  if node's left is nil:
    give node's item
  end
  let cl be check tree (node's left)
  let cr be check tree (node's right)
  give node's item + cl - cr
end

let max_depth be 12
let root be make tree (0, max_depth)
let check be check tree root
show check
