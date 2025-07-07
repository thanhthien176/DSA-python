class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

def detectCycle(head: ListNode) -> ListNode:
    if not head or not head.next:
        return None
    
    # Giai đoạn 1: Phát hiện chu kỳ
    slow = head
    fast = head
    
    while fast and fast.next:
        slow = slow.next          # Di chuyển 1 bước
        fast = fast.next.next     # Di chuyển 2 bước
        if slow == fast:          # Gặp nhau, có chu kỳ
            # Giai đoạn 2: Tìm nút bắt đầu chu kỳ
            slow = head
            while slow != fast:
                slow = slow.next
                fast = fast.next
            return slow  # Nút bắt đầu chu kỳ
    
    return None  # Không có chu kỳ