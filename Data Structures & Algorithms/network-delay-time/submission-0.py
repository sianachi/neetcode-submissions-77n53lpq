class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # k = source
        aj = defaultdict(list) 

        #All the nodes are represented by numbers not objects!
        for src, dest, time_taken in times:
            aj[src].append([dest, time_taken])
        
        scd = {}

        min_heap = [[0, k]]

        while min_heap:

            current_dist, current_node = heapq.heappop(min_heap)

            if current_node in scd:
                continue

            scd[current_node] = current_dist

            for nbr, tt in aj[current_node]:
                if nbr not in scd:
                    td = current_dist + tt
                    heapq.heappush(min_heap, [td, nbr])
        
        if len(scd) != n:
            return -1

        return max(scd.values())