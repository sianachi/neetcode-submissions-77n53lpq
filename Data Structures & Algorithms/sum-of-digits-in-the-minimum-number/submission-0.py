class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        min_number = min(nums)

        output = 0 
        while min_number > 0:
            output += min_number % 10
            min_number //= 10 
        
        return 1 if output % 2 == 0 else 0