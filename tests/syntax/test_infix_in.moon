let (list: List) in sorted form:
  if list's length <= 1 give list

  let pivot be list[end / 2]

  let left be [ for each x in list keep x if x < pivot ]
  let middle be [ for each x in list keep x if x = pivot ]
  let right be [ for each x in list keep x if x > pivot ]

  give left in sorted form + middle + right in sorted form
end

let unsorted be [5, 3, 1, 4, 2]
show unsorted in sorted form
# expect: [1, 2, 3, 4, 5]
