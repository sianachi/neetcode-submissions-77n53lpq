class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        max_times = len(nums) // 3

        output = [] 

        nums.sort()  

        current = nums[0]
        current_count = 0

        for num in nums:
            
            if num == current:
                print(num)
                current_count += 1
            else:
                current = num
                current_count = 1
        
            if current_count > max_times:
                if not current in output:
                    output.append(current)


        return output