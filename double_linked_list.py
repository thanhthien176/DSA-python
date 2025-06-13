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
        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            self.tail = temp.prev
            self.tail.next = None
            temp.prev = None
        self.length -= 1
        return temp
    
    def prepend(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.head.prev = new_node
            new_node.next = self.head
            self.head = new_node
        self.length += 1
        return True
    
    def pop_first(self):
        if self.length == 0:
            return None
        temp = self.head
        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            self.head = temp.next
            self.head.prev = None
            temp.next = None
        self.length -= 1
        return temp
    
    def get(self, index):
        if self.length == 0 or index >= self.length:
            return None
        if index >= self.length // 2:
            temp = self.tail
            for _ in range(self.length-1, index, -1):
                temp = temp.prev
        else:
            temp = self.head
            for _ in range(index):
                temp = temp.next
        return temp
        
    def partition_list(self, x):
        if self.length <= 1:
            return True
        dummy1 = Node(0)
        dummy2 = Node(0)
        prev01 = dummy1
        prev02 = dummy2
        current = self.head
        while current:
            if current.value < x:
                prev01.next = current
                current.prev = prev01
                prev01 = current
            else:
                prev02.next = current
                current.prev = prev02
                prev02 = current
            current = current.next
        prev01.next = dummy2.next    
        self.head = dummy1.next
        prev02.next = None
        if dummy2.next:
            dummy2.next.prev = prev01
        self.head.prev = None
        
    def swap_list(self):
        if self.length <= 1:
            return
        dummy = Node(0)
        dummy.next = self.head
        pre_swap = dummy
        first = pre_swap.next
        while first and first.next:
            second = first.next
            
            # Swap first and second
            first.next = second.next 
            if second.next:
                second.next.prev = first
            first.prev = second
            second.next = first
             
            pre_swap.next = second
            second.prev = pre_swap
            
            # Move to next pair
            pre_swap = first
            first = first.next
        self.head = dummy.next
        self.head.prev = None
            
            
  
    def __str__(self):
        temp = self.head
        str_list = "None"
        while temp:
            str_list += "->" + str(temp.value)
            temp = temp.next
        return str_list+"->None"
        
new_list = DoubleLinkedList(10)
new_list.append(19)
new_list.prepend(23)
new_list.prepend(30)
new_list.prepend(25)
new_list.append(7)
new_list.append(11)


print(new_list)

new_list.swap_list()


print(new_list)



