class Solution:
    def reverse(self, x: int) -> int:
        if x>=0:
            st=str(x)
            rev=st[::-1]
            if rev.zfill(10)>"2147483647":
                return 0
            return int(rev)
        else:
            rev=str(x)[1:][::-1]
            if rev.zfill(10)>"2147483647":
                return 0
            return int("-"+ rev)
        if new_x not in range(-2**31, 2**31):
            return 0
        return new_x