# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        groupPrev = dummy
        while True:
            kth = self.getkth(groupPrev,k)
            if not kth:
                break
            groupNext  = kth.next

            prev = kth.next
            second = groupPrev.next
            while second!=groupNext:
                tmp = second.next
                second.next = prev
                prev = second
                second = tmp
            tmp = groupPrev.next
            groupPrev.next = kth
            groupPrev = tmp
        return dummy.next

    
    
    def getkth(self,curr,k):
        while k and curr:
            curr =curr.next
            k -=1
        return curr