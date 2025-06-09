class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None

class DoubleLinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
    
    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:  
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
        self.length += 1
        return True
    
    def pop(self):
        if self.length == 0:
            return None
        temp = self.tail
        self.tail = temp.prev
        temp.prev = None
        self.tail.next = None
        self.length -= 1
        if self.length == 0:
            self.head = None
            self.tail = None
        return temp
        

  
    def __str__(self):
        temp = self.head
        str_list = "Head"
        while temp:
            str_list += "->" + str(temp.value)
            temp = temp.next
        return str_list
        
new_list = DoubleLinkedList(10)
new_list.append(19)
print(new_list.pop().value)

print(new_list)