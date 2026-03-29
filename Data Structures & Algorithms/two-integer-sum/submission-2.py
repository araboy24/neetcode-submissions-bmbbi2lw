class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, n in enumerate(nums):
            n2 = target - n
            try:
                i2 = nums.index(n2, i+1)
                return [i, i2]
            except ValueError:
                continue
        