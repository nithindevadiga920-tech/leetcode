class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        missing = set(range(n + 1)) - set(nums)
        return missing.pop()
        