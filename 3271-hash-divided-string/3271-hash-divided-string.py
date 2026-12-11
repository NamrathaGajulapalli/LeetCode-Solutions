class Solution:
    def stringHash(self, s: str, k: int) -> str:
        r=''
        l=0
        sumi=0
        for i in range(len(s)):
            if l<k:
                sumi+=ord(s[i])-97
                l+=1
            if l==k:
                x=sumi%26
                r+=chr(97+x)
                l=0
                sumi=0
        return r        





        