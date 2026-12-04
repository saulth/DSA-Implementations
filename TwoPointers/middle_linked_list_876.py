# Time complexity O(n)
# Space complexity O(1)

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def middle_node(head: ListNode | None) -> ListNode | None:
    slow = fast = head
    while fast.next:
        if fast.next.next:
            fast = fast.next.next
            slow = slow.next
        else:
            return slow.next
    return slow

n5 = ListNode(5)
n4 = ListNode(4, n5)
n3 = ListNode(3, n4)
n2 = ListNode(2, n3)
n1 = ListNode(1, n2)

print(middle_node(n1).val)
