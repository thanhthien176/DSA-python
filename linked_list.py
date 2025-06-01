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
        # if not self.head:
        #     self.head = new_node
        #     self.tail = new_node
        #     self.length = 1
        #     return True
        # temp = self.head
        # self.head = new_node
        # self.head.next = temp
        # self.length += 1
        # return True
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.length += 1
        return True
    
    def pop_first(self):
        if self.length == 0:
            return None
        temp = self.head
        self.head = self.head.next
        temp.next = None
        self.length -= 1
        if self.length == 0:
            self.tail = None
        return temp
        # elif self.length == 1:
        #     temp = self.head
        #     self.head = None
        #     self.tail = None
        # else:
        #     temp = self.head
        #     self.head = temp.next
        # self.length -= 1
        # return temp
            
            

link_list = LinkedList(10)
link_list.print_list()

link_list.pop_list()
link_list.print_list()

link_list.prepend(5)
link_list.print_list()

link_list.prepend(7)
link_list.print_list()

link_list.prepend(9)
link_list.print_list()

link_list.append_list(11)
link_list.print_list()

print(link_list.pop_first())
link_list.print_list()



