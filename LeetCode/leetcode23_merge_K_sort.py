class Node():
    def __init__(self, value=0):
        self.value = value
        self.next = None

    def __str__(self):
        str_node = 'head'
        temp = self
        while temp:
            str_node += '->'+ str(temp.value)
            temp = temp.next
        return str_node + '->tail' 
class LinkedList():
    def __init__(self, value = 0):
        new_node = Node(value)
        self.head = new_node
    
    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next 
            temp.next = new_node  

    def __str__(self):
        temp = self.head
        str_list = 'None'
        while temp:
            str_list += '->' + str(temp.value)
            temp = temp.next
        str_list += '->tail'
        return str_list

def main():
    list_node = LinkedList(1)
    list_node.append(3)
    list_node.append(6)
    list_node.append(8)
    list_node.append(9)
    list_node01 = LinkedList(1)
    list_node01.append(4)
    list_node01.append(9)
    list_node01.append(12)
    list_node02 = LinkedList(4)
    list_node02.append(6)
    list_node02.append(7)

    lists = []
    lists.append(list_node)
    lists.append(list_node01)
    lists.append(list_node02)

    for list_node in lists:
        print(list_node)
    
    solution = Solution()
    merged_sort = solution.mergeKList([l.head for l in lists])
    print(merged_sort)
   
    

class Solution():
    def mergeKList(self, lists):
        if lists is None:
            return None
        return self.mergeHelper(lists, 0, len(lists)-1)
    
    def mergeHelper(self, lists, left, right):
        if left == right:
            return lists[left]
        if left > right:
            return None
        mid = (right - left) // 2
        l1 = self.mergeHelper(lists, left, mid)
        l2 = self.mergeHelper(lists, mid+1, right)
        return self.mergeSortedList(l1, l2)
    
    def mergeSortedList(self, l1, l2):
        dummy = Node()
        tail = dummy
        while l1 and l2:
            if l1.value <= l2.value:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next 
            tail = tail.next
        tail.next = l1 if l1 else l2
        
        return dummy.next
    
    
if __name__ == "__main__":
    main()
        
    
        


       
        