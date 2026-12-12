class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        
        while curr and curr.next:
            if curr.val == curr.next.val:
                # Skip the duplicate node
                curr.next = curr.next.next
            else:
                # Move forward only when no duplicate was removed
                curr = curr.next
                
        return head