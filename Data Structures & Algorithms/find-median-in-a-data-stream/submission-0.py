class MedianFinder:

    def __init__(self):
       self.__min_heap = []
       self.__max_heap = []

    def addNum(self, num: int) -> None:
       # Max heap stores smaller half (negated), min heap stores larger half
       if not self.__max_heap or num <= -self.__max_heap[0]:
           heapq.heappush(self.__max_heap, -num)
       else:
           heapq.heappush(self.__min_heap, num)

       # Rebalance heaps so size difference is at most 1
       if len(self.__max_heap) > len(self.__min_heap) + 1:
           heapq.heappush(self.__min_heap, -heapq.heappop(self.__max_heap))
       elif len(self.__min_heap) > len(self.__max_heap) + 1:
           heapq.heappush(self.__max_heap, -heapq.heappop(self.__min_heap))

    def findMedian(self) -> float:
        min_heap_len = len(self.__min_heap)
        max_heap_len = len(self.__max_heap)

        if max_heap_len > min_heap_len:
            return float(-self.__max_heap[0])
        elif min_heap_len > max_heap_len:
            return float(self.__min_heap[0])
        else:
            return (-self.__max_heap[0] + self.__min_heap[0]) / 2.0