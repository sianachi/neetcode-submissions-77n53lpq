class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        buffer = []
        output = []
        self.get_subsets(nums, buffer, 0, output)

        return output

    def get_subsets(self, nums: List[int], buffer: List[int], index: int, output: List[List[int]]):

        # Base case
        if index == len(nums):
            output.append(buffer)
            return

        # Do one with the current index and one without
        buffer.append(nums[index])
        self.get_subsets(nums, list(buffer), index + 1, output)

        # Backtrack and remove current
        buffer.pop()
        self.get_subsets(nums, list(buffer), index + 1, output)