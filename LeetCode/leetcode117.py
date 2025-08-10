class TreeNode():
    def __init__(self, value=0, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
        self.next = None
        

def print_tree(node):
    if node is None:
        return
    left_val = node.left.value if node.left else "None"
    right_val = node.right.value if node.right else "None"
    node_next = node.next.value if node.next else "None"
    print(f'{node.value}: L:{left_val} - R:{right_val}')
    print(f'{node.value} next: {node_next}')
    print_tree(node.left)
    print_tree(node.right)

# connect with find_node_next function
def connect(self, root):
        """
        :type root: Node
        :rtype: Node
        """
        if root is None:
            return None
        if root.left:
            if root.right:
                root.left.next = root.right
            else:
                root.left.next = self.find_node_next(root.next)
        if root.right:
            root.right.next = self.find_node_next(root.next)
        
        self.connect(root.right)
        self.connect(root.left)

        return root
def find_node_next(self, node):
    while node:
        if node.left:
            return node.left
        if node.right:
            return node.right
        
        node = node.next
    return None


# Find next with dummy
def connect_dummy(root):
    if not root:
        return None
    
    curr = root
    dummy = TreeNode()
    while curr:
        tail = dummy
        while curr:
            if curr.left:
                tail.next = curr.left
                tail = tail.next
            if curr.right:
                tail.next = curr.right
                tail = tail.next
            curr = curr.next
        curr = dummy.next
        dummy.next = None
    return root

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

preorder = [3,9,5,2,10,8,20,15,7]
inorder = [2,5,9,8,10,3,15,20,7]

root = buildTree_01(preorder, inorder)

root = connect_dummy(root)

print_tree(root)
