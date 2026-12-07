class Solution:
    def firstUniqChar(self, s: str) -> int:
        x=len(s)
        for i in set(s):
            if s.count(i)==1 and s.find(i)<x:
                x=s.find(i)
        if x!=len(s):
            return x
        else:
            return -1