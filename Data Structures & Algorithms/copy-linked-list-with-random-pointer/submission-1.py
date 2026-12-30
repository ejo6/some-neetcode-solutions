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

        # Algorithm:
        #   nodes = {}
        #
        #   for node in original_list[1:]:
        #       copy = id(Node(node.val))
        #       nodes[copy] = id(node)
        #   
        #   for copy, original in nodes.items():
        #       copy.next = nodes[copy].next
        #       copy.random = nodes[copy].random
        #   
        #   return nodes[head]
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