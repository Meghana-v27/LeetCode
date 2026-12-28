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
        res=[]
        def flat(cur):
            while cur!=None:
                res.append(cur)
                if cur.child!=None:
                    flat(cur.child)
                cur=cur.next
        flat(head)
        for i in range(0,len(res)):
            res[i].child=None
            if i==0:
                res[i].prev=None
            else:
                res[i].prev=res[i-1]
            if i==len(res)-1:
                res[i].next=None
            else:
                res[i].next=res[i+1]
        return head