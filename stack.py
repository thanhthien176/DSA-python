class Node():
    def __init__(self, value):
        self.value = value
        self.next = None

class Stack():
    def __init__(self, value):
        new_node = Node(value)
        self.top = new_node
        self.height = 1
    
    def push(self, value):
        new_node = Node(value)
        if not self.top:
            self.top = new_node
        else:
            new_node.next = self.top
            self.top = new_node
        self.height += 1
    
    def pop(self):
        if not self.top:
            return None
        temp = self.top
        self.top = temp.next
        temp.next = None
        self.height -= 1
        return temp.value
        
    def __str__(self):
        temp = self.top
        str_stack = 'top'
        while temp:
            str_stack += "->" + str(temp.value)
            temp = temp.next
        str_stack += "->None"
        return str_stack
    

new_stack = Stack(10)
print(new_stack)

new_stack.push(15)
new_stack.push(13)
print(new_stack)

print(new_stack.pop())
print(new_stack.pop())
print(new_stack.pop())
print(new_stack.pop())

print(new_stack)
