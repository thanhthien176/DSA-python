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
        
            
        
        
        
def addTwoSum(l1, l2):
    dummy = Node()
    prev = dummy
    carry = 0
    while l1 or l2 or carry:
        val1 = l1.value if l1 else 0
        val2 = l2.value if l2 else 0
        total = val1+val2+carry
        prev.next = Node(total%10)
        carry = total // 10
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
        prev = prev.next
    
    return dummy.next

def r_addTwoSum(l1, l2):
    def add(l1,l2, carry):
        if not l1 and not l2 and carry == 0:
            return None
        val1 = l1.value if l1 else 0
        val2 = l2.value if l2 else 0
        total = val1 + val2 + carry
        carry = total // 10
        node = Node(total%10)
        next1 = l1.next if l1 else None
        next2 = l2.next if l2 else None
        node.next = add(next1, next2, carry)
        return node
    
    return add(l1, l2, 0)
        

l1 = LinkedList(7)
l1.append(8)
l1.append(6)
print(l1)
l2 = LinkedList(8)
l2.append(5)
l2.append(9)
print(l2)

l3 = LinkedList()
# l3.head = addTwoSum(l1.head, l2.head)
l3.head = r_addTwoSum(l1.head, l2.head)
print(l3)

    

     