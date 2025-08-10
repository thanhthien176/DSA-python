class TreeNode():
    def __init__(self, value=0, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
        

def print_tree(node):
    if node is None:
        return
    left_val = node.left.value if node.left else "None"
    right_val = node.right.value if node.right else "None"
    print(f'{node.value}: L:{left_val} - R:{right_val}')
    print_tree(node.left)
    print_tree(node.right)   
def buildTree(preorder, inorder):
        
    mapping = {}
    for i, num in enumerate(inorder):
        mapping[num] = i
    pre_idx = [0]  # Type int is immutable, type list is mutable
    def build(start, end):
        if start > end:
            return None
        root_val = preorder[pre_idx[0]]
        root = TreeNode(root_val)
        pre_idx[0] += 1
        
        index = mapping[root_val]
        root.left = build(start,index-1)
        root.right = build(index+1, end)
        return root
    return build(0,len(preorder)-1)
def buildTree_01(preorder, inorder):
    val_to_index = {val: idx for idx, val in enumerate(inorder)}

    def build(pre_start, in_start, in_end):
        if in_start > in_end:
            return None

        root_val = preorder[pre_start]
        root = TreeNode(root_val)

        index = val_to_index[root_val]
        left_size = index - in_start

        root.left = build(pre_start + 1, in_start, index - 1)
        root.right = build(pre_start + 1 + left_size, index + 1, in_end)

        return root

    return build(0, 0, len(inorder) - 1)

preorder = [3,9,5,10,20,15,7]
inorder = [5,9,10,3,15,20,7]

root = buildTree_01(preorder, inorder)
print_tree(root)

        