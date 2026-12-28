class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        score = [0] * (n + 1)

        for u, v in trust:
            score[u] -= 1
            score[v] += 1
                
        for s in range(1, n + 1):
            if score[s] == (n - 1):
                return s

        return -1



