"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head==None:
            return None
        cur=head
        while cur!=None:
            temp=Node(cur.val)
            temp.next=cur.next
            cur.next=temp
            cur=cur.next.next
        cur=head
        while cur!=None:
            if cur.random==None:
                cur.next.random=None
            else:
                cur.next.random=cur.random.next
            cur=cur.next.next
        cur=head
        dummy_node=Node(-1)
        res=dummy_node
        while cur!=None:
            if cur.next==None:
                res.next=None
            else:
                res.next=cur.next
                res=res.next
            cur.next=cur.next.next
            cur=cur.next
        return dummy_node.next
                
