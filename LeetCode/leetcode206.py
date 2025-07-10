class Node():
    def __init__(self, value =0):
        self.value = value
        self.next = None
class LinkedList():
    def __init__(self, value = 0):
        new_node = Node(value)
        self.head = new_node
    
    def append(self, value):
        if self.head is None:
            self.head = Node(value)
        temp = self.head
        while temp and temp.next:
            temp = temp.next
        temp.next = Node(value)        
        
    def __str__(self):
        temp = self.head
        str_list = 'head'
        while temp:
            str_list += '->' + str(temp.value)
            temp = temp.next
        return str_list

def r_reverseLinkedList(head):
    if head is None or head.next is None:
        return head
    
    r_reverseLinkedList(head.next)
    
    head.next.next = head
    head.next = None
    return head


    
        