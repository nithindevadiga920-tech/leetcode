class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l1=[]
        for i in nums1:
            if i in nums2:
                l1.append(i)
        return list(set(l1))