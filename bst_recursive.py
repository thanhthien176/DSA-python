class Node():
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
class BinarySearchTree():
    def __init__(self):
        self.root = None
        
    def _r_insert(self, current_node, value):
        if current_node == None:
            return Node(value)
        if value < current_node.value:
            current_node.left = self._r_insert(current_node.left, value)
        elif value > current_node.value:
            current_node.right = self._r_insert(current_node.right, value)
        return current_node
            
    def r_insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._r_insert(self.root, value)
        
        
def print_tree(node):
    if node is None:
        return
    left_val = node.left.value if node.left else "None"
    right_val = node.right.value if node.right else "None"
    print(f'{node.value}: left - {left_val} right - {right_val}')
    if node.left:
        print_tree(node.left)
    if node.right:
        print_tree(node.right)
    

bst = BinarySearchTree()
bst.r_insert(20)
bst.r_insert(18)
bst.r_insert(16)
bst.r_insert(29)
bst.r_insert(17)
bst.r_insert(30)

print_tree(bst.root)
    
            
        
        
