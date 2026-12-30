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
        if not head: return None
        
        nodes = {}
        curr = head

        while curr is not None:
            copy = Node(curr.val)
            nodes[curr] = copy
            curr = curr.next

        for original, copy in nodes.items():
            copy.next = nodes.get(original.next, None) 
            copy.random = nodes.get(original.random, None) 

        return nodes[head]

        # Imagine each copy is +0xA in in memory:
        # {
        #  0x00: 0xA0,
        #  0x04: 0xA4,
        #  0x08: 0xA8,
        #  0x0C: 0xAC
        # }
        #