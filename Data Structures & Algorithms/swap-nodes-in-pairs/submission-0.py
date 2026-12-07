# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        groupPrev = dummy
        while True:
            kth=self.getKth(groupPrev,2)
            if not kth:
                break
            groupNext = kth.next

            second = groupPrev.next
            prev = kth.next

            while second != groupNext:
                tmp = second.next
                second.next  = prev
                prev = second
                second = tmp
            
            tmp = groupPrev.next
            groupPrev.next = kth
            groupPrev = tmp

        return dummy.next



    
    def getKth(self,curr,k):
        while curr and k:
            curr = curr.next
            k-=1
        return curr
