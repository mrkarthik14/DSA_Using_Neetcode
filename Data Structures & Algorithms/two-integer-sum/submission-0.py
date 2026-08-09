class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashset = {}
        for i, num in enumerate(nums):
            comp = target - num
             
            if comp in hashset:
                return [hashset[comp], i]
            hashset[num]=i
        return []