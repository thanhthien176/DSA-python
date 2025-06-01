class Node():
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList():
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
    
    def print_list(self):
        values = []
        temp = self.head
        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next
        values.append("None")
        print("->".join(values))
    
    def append_list(self, value):
        new_node = Node(value)
        if self.head:
            self.tail.next = new_node
            self.tail = new_node
        else:
            self.head = new_node
            self.tail = new_node
        self.length += 1
        return True
    
    def pop_list(self):
        result = None
        if self.length == 0:
            print("Linked List is not found")
            return None
        elif self.length == 1:
            self.head = None
            self.tail = None
        else:
            temp = self.head
            while temp.next != self.tail:
                temp =temp.next
            result = temp.next
            temp.next = None
            self.tail = temp

        self.length -=1
        return result
    
    def prepend(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        temp = self.head
        self.head = new_node
        self.head.next = temp
        self.length += 1
        return True
            
            

linked_list = LinkedList(4)
linked_list.append_list(12)
linked_list.append_list(20)

print(linked_list.head.value)
print(linked_list.tail.value)
linked_list.print_list()

linked_list.pop_list()
linked_list.print_list()

linked_list.prepend(25)
linked_list.print_list()


