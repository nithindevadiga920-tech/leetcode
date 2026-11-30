class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d1={}
        if len(s)!=len(t):
            return False
        for i,char in enumerate(s):
            if char not in d1:
                d1[char]=t[i]
            else:
                if d1[char]!=t[i]:
                    return False
        if len(d1.values())!=len(set(d1.values())):
            return False
        return True    