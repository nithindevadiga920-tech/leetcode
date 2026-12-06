class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result=[]
        def backtrack(current_path):
            # Base case: if the current permutation has all numbers, save a copy
            if len(current_path) == len(nums):
                result.append(current_path[:])
                return
            for num in nums:
                # Skip numbers already used in the current path
                if num in current_path:
                    continue               
                # Choose
                current_path.append(num)
                # Explore
                backtrack(current_path)
                # Un-choose (Backtrack)
                current_path.pop()
        backtrack([])
        return result