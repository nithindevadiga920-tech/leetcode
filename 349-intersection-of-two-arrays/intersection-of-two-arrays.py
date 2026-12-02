class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l1=[]
        s1=set(nums1)
        s2=set(nums2)
        for i in s1:
            if i in s2:
                l1.append(i)
        return l1