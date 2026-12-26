import heapq

class Solution:
    def getOrder(self,tasks: list[list[int]]) -> list[int]:
        indexed_tasks = sorted(
            (enqueue, proc, idx) for idx, (enqueue, proc) in enumerate(tasks)
        )

        n = len(indexed_tasks)
        heap: list[tuple[int, int]] = []
        ans: list[int] = []

        time = 0
        i = 0

        while len(ans) < n:
            if not heap and time < indexed_tasks[i][0]:
                time = indexed_tasks[i][0]

            while i < n and indexed_tasks[i][0] <= time:
                enqueue, proc, idx = indexed_tasks[i]
                heapq.heappush(heap, (proc, idx))
                i += 1

            proc, idx = heapq.heappop(heap)
            ans.append(idx)
            time += proc

        return ans