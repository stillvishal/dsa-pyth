class Solution():
    def hasCycle(self,head):
# 1. Start both pointers at the head of the list
        slow = head
        fast = head

        # 2. Move them until fast hits the end (None) or they meet
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True  # Cycle found!

        return False  # No cycle

def hasCycle(self, head):
    visited = set()
    curr = head
    
    while curr is not None:
        # Check if this exact node object (address) was already seen
        if curr in visited:
            return True
        
        # Otherwise, save this node object and keep moving
        visited.add(curr)
        curr = curr.next
        
    # If we reach None, the list ended cleanly (no cycle)
    return False