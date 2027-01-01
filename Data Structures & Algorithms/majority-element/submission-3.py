class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        items = {}
        length = len(nums)

        for num in nums:
            if num in items:
                items[num] += 1
            else:
                items[num] = 1
                
        for num in nums:
            if items[num] > length / 2:
                return num
            
