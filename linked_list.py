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
    def get(self, index):
        if index < 0 or index >= self.length:
            return None
        temp = self.head
        for _ in range(index):
            temp = temp.next
        
        return temp
    
    def set_list(self, index, value):
        temp = self.get(index)
        if temp:
            temp.value = value
            return True
        return False
    
    def insert(self, index, value):
        if index < 0 or index > self.length:
            return False
        if index == 0:
            return self.prepend(value)
        if index == self.length:
            return self.append_list(value)
        new_node = Node(value)
        temp = self.get(index-1)
        new_node.next =temp.next
        temp.next = new_node
        self.length += 1
        return True
    
    def remove(self, index):
        if index < 0 or index >= self.length:
            return None
        if index == 0:
            return self.pop_first()
        if index == self.length-1:
            return self.pop_list()
        prev = self.get(index-1)
        # temp = self.get(index)  => O(index)
        # temp = prev.next  => O(1)
        temp = prev.next
        prev.next = temp.next
        temp.next = None
        self.length -= 1
        return temp
    
    def reverse(self):
        temp = self.head
        self.head = self.tail
        self.tail = temp
        after = temp.next
        before = None
        for _ in range(self.length):
            after = temp.next
            temp.next = before
            before = temp
            temp = after
    
    def remove_duplicates(self):
        if not self.head:
            return False
        current = self.head
        values = {current.value}
        while current.next:
            if current.next.value in values:
                current.next = current.next.next
                self.length -= 1
            else:
                current = current.next
                values.add(current.value)
        
        return True
        # while current:
        #     runner = current
        #     while runner.next:
        #         if runner.next.value == current.value:
        #             runner.next = runner.next.next
        #             self.length -= 1
        #         else:
        #             runner = runner.next
        #     current = current.next
        return True
    
        
            
            

link_list = LinkedList(10)
link_list.print_list()

link_list.pop_list()
link_list.print_list()

print("Prepend method")
link_list.prepend(5)
link_list.print_list()

link_list.prepend(7)
link_list.print_list()

link_list.prepend(9)
link_list.print_list()

print("Append method")
link_list.append_list(11)
link_list.print_list()

print("Pop first method")
print(link_list.pop_first().value)
link_list.print_list()

print("Get method")
print(link_list.get(2).value)

print("Set method")
link_list.print_list()
link_list.set_list(2, 20)
link_list.print_list()

print("Insert node method")
link_list.insert(2,9)
link_list.print_list()
link_list.insert(0,10)
link_list.print_list()
link_list.insert(5,32)
link_list.print_list()
print(link_list.insert(7,10))
link_list.print_list()

print("Remove node method:")
print(link_list.remove(3).value)
link_list.print_list()
print(link_list.remove(0).value)
link_list.print_list()
print(link_list.remove(3).value)
link_list.print_list()
print(link_list.remove(3))

print("Reverse node method:")
link_list.reverse()
link_list.print_list()

print("Remove Duplicates method")
link_list.append_list(10)
link_list.append_list(5)
link_list.append_list(10)
link_list.append_list(8)
link_list.append_list(5)
link_list.print_list()
print(link_list.length)
link_list.remove_duplicates()
link_list.print_list()
print(link_list.length)

print()
ll = LinkedList(5)
ll.append_list(5)
ll.append_list(5)
ll.print_list()
ll.remove_duplicates()
ll.print_list()









