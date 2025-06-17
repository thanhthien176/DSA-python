class Node():
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree():
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return True
        temp = self.root
        while temp:
            if temp.value == value:
                return False
            if temp.value < value:
                if temp.right == None:
                    temp.right = new_node
                    return True
                temp = temp.right
            else:
                if temp.left == None:
                    temp.left = new_node
                    return True
                temp = temp.left
                
def print_tree(node):
    if node is None:
        return
    left_val = node.left.value if node.left else "None"
    right_val = node.right.value if node.right else "None"
    print(f'{node.value}: L:{left_val} - R:{right_val}')
    print_tree(node.left)
    print_tree(node.right)        

bst = BinarySearchTree()
bst.insert(15)
bst.insert(17)
bst.insert(6)
bst.insert(15)
bst.insert(20)
bst.insert(30)
bst.insert(13)
print_tree(bst.root)



