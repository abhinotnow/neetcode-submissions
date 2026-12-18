# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        l = 0
        curr = head
        while curr != None:
            l += 1
            curr = curr.next
        if l%2 == 1:
            target = l//2
        else:
            target = l/2
        l = 0
        curr = head
        while l!=target:
            curr = curr.next
            l += 1
        return curr