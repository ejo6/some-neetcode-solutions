class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Ready heap
        frequency = defaultdict(int)
        for t in tasks:
            frequency[t] += 1
        
        ready = [v for v in frequency.values()]
        heapq.heapify_max(ready)

        # Cooldown (waiting) queue: (next usable cycle, frequency)
        waiting = deque()
        cycle = 0
        res = 0

        while ready or waiting:
            # 1. Move all runnable tasks into ready
            while waiting:
                if waiting[0][0] <= cycle: # top task is ready
                    _, freq = waiting.popleft()
                    heapq.heappush_max(ready, freq)
                    continue
                break
                    
            # 2. Run the top task in the heap
            if not ready:
                cycle += 1
                res += 1
                continue
            else:
                freq = heapq.heappop_max(ready)
                if freq > 1: waiting.append(((cycle + n + 1), (freq - 1)))
                cycle += 1
                res += 1
                continue

        return res

        # Always take the task with the most duplicates that is ready to run
        #   -> use max_heap to track frequency, only tasks not in waiting
        #   -> use queue waiting to track cooldowns (next usable cycle, frequency)
        #   -> since we're not returning an order, we DO NOT need task names
        # Every cycle:
        #   1. move all runnable tasks into the max_heap
        #   2. run the top task in the heap
        #       -> if ready is empty, jump cycle to the next 
        #       -> move it to the waiting queue



