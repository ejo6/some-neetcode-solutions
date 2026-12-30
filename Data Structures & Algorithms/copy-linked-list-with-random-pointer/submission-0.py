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
        newHead = None

        while head is not None:
            copy = Node(head.val)
            nodes[head] = copy
            if not newHead: 
                newHead = copy
            head = head.next

        for original, copy in nodes.items():
            Onext = original.next
            Orandom = original.random
            copy.next = nodes[Onext] if Onext else None
            copy.random = nodes[Orandom] if Orandom else None

        return newHead

        # Algorithm:
        #   nodes = {}
        #   newHead = None
        #
        #   for node in original_list[1:]:
        #       copy = id(Node(node.val))
        #       if not newHead: 
        #           newHead = copy
        #       nodes[copy] = id(node)
        #   
        #   for copy, original in nodes.items():
        #       copy.next = nodes[copy].next
        #       copy.random = nodes[copy].random
        #   
        #   return 
        # For each node, track the {old addr:new addr} 
        # Since two values can be equal, track the address as the key (not self.val), 
        # Imagine each copy is +0xA in in memory:
            # {
            #  0x00: 0xA0,
            #  0x04: 0xA4,
            #  0x08: 0xA8,
            #  0x0C: 0xAC
            # }
        #