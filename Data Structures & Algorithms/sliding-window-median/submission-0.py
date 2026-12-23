import bisect

class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        output = []
        window = sorted(nums[:k])

        for i in range(k, len(nums) + 1):
            if k % 2 == 1:
                median = float(window[k // 2])
            else:
                median = (window[k // 2 - 1] + window[k // 2]) / 2.0
            output.append(median)

            if i < len(nums):
                window.remove(nums[i - k])
                bisect.insort(window, nums[i])

        return output