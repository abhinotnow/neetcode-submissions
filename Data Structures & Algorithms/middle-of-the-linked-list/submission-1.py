# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        length = 0
        node = head
        while node != None:
            length += 1
            node = node.next
        target = length//2
        length = 0
        node = head
        while length != target:
            length +=1
            node = node.next
        return node