"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        curr=head
        while curr!=None:
            if curr.child!=None:
                next_node=curr.next
                curr.next=curr.child
                curr.next.prev=curr
                tail=curr.child
                while tail.next!=None:
                    tail=tail.next
                tail.next=next_node
                if next_node!=None:
                    next_node.prev=tail
                curr.child=None
            curr=curr.next
        return head