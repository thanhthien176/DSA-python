class Node():
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList():
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length =1
    
    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
            self.length = 1
        else:
            self.tail.next = new_node
            self.tail = self.tail.next
            self.length += 1
    
    def __str__(self):
        result = 'head'
        if not self.head:
            return result
        temp = self.head
        while temp:
            result += '->' + str(temp.value)
            temp = temp.next
        return result
    
    def bubble_sort(self):
        if self.length < 2:
            return
        
        sorted_until = None
        count = 0
        while sorted_until != self.head.next:
            current = self.head
            count += 1
            while current.next != sorted_until:
                next_node = current.next
                if current.value > next_node.value:
                    current.value, next_node.value = next_node.value, current.value
                current = current.next
                count += 1
            sorted_until = current
        return count
    
    def my_bubble_sort(self):
        count = 0
        if self.length <= 1:
            return
        sorted_until = None
        swapped = False
        for _ in range(self.length-1, 0, -1):
            current = self.head
            count += 1
            while current.next != sorted_until:
                nxt = current.next
                if current.value > nxt.value:
                    current.value, nxt.value = nxt.value, current.value
                    swapped = True
                current = current.next
                count += 1
            sorted_until = current
            if not swapped:
                break
        return count
    
    def insertion_sort(self):
        if self.length < 2:
            return
        
        sorted_list_head = self.head
        unsorted_list_head = self.head.next
        sorted_list_head.next = None
        
        while unsorted_list_head is not None:
            current = unsorted_list_head
            unsorted_list_head = unsorted_list_head.next
            
            if current.value < sorted_list_head.value:
                current.next = sorted_list_head
                sorted_list_head = current
            else:
                search_pointer = sorted_list_head
                while search_pointer.next is not None and current.value > search_pointer.next.value:
                    search_pointer = search_pointer.next
                current.next = search_pointer.next
                search_pointer.next = current
        
        self.head = sorted_list_head
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        self.tail = temp

            
                
ll = LinkedList(8)
ll.append(6)
ll.append(3) 
ll.append(4) 
ll.append(7) 
ll.append(2) 
ll.append(1)
ll.append(9) 
ll.append(10)
ll.append(13) 
ll.append(11) 
 
 

print(ll)

count01 = ll.bubble_sort()
print(count01)
print(ll)

count = ll.my_bubble_sort()
print(count)
print(ll)

