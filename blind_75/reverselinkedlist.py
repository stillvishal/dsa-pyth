
class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution(object):
    def reverseList(self, head):
        prev = None
        curr = head
        while curr != None:
            last = ListNode(curr.val)
            last.next = prev
            prev = last
            curr = curr.next
        return prev


def reverseList2(self, head):
        prev = None
        curr = head
        while curr != None:
            nxt = curr.next

            curr.next = prev
            prev = curr
            curr = curr.next
        return prev
