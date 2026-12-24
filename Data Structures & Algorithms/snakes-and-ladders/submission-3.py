from collections import deque

class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        # We can construct a directed graph between each cell of the board and the cell it jumps to
        #   -> nodes are cells, so n*n nodes
        #   -> for each node: outbound edges are: set([getJump(i) for i in range(l+1, min(l+7, n*n + 1))])
        # run bfs to find the shortest path
        
        n = len(board)
        target = n*n

        def getJump(label: int):
            i = label - 1
            row = n - (i // n) - 1
            if (i // n) % 2 == 0:
                col = i % n
            else:
                col = n - (i % n) - 1
            j = board[row][col]
            return j if j != -1 else label

        # Construct graph (adjacency list)
        # graph = {}
        # for l in range(1, n*n+1):
        #     jumps = [getJump(i) for i in range(l+1, min(l+7, n*n + 1))]
        #     graph[l] = set(jumps)
        
        # BFS Traverse
        q = deque([(1, 0)])
        visited = {1}

        while q:
            u, dist = q.popleft()
            jumps = [getJump(i) for i in range(u+1, min(u+7, n*n + 1))]
    
            for v in jumps:
                # We've reached the end
                if v == target:
                    return dist + 1
                if v not in visited and v != u:
                    visited.add(v)
                    q.append((v, dist + 1))

        return -1    
    
