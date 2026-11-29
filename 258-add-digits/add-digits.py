class Solution:
    def addDigits(self, num: int) -> int:
        x=0
        for i in str(num):
            x+=int(i)
            if x>9:
                n=len(str(x))
                x=x-9
        return x