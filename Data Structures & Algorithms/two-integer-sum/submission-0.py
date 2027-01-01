class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        table = {}
        for i in range(len(nums)):
            value_needed = target - nums[i]
            if value_needed in table:
                return [table[value_needed], i]
            table[nums[i]] = i
            
