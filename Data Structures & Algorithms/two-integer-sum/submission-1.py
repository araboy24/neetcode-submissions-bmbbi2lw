class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        p1 = 0
        p2 = len(nums) - 1
        for i, n in enumerate(nums):
            n2 = target - n
            try:
                i2 = nums.index(n2, i+1)
                return [i, i2]
            except ValueError:
                continue
        