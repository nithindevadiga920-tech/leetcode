import math
class Solution:
    def integerBreak(self, n: int) -> int:
        if n==2:
            return 1
        if n==3:
            return 2
        l=[]
        k=n
        while k>4:
            l.append(3)
            k-=3
        if sum(l)!=n:
            l.append(n-sum(l))
        return math.prod(l)
