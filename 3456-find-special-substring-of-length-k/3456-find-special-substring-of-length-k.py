class Solution:
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        if len(s)==1:
            return True
        s=list(s)
        for i in range(len(s)-k+1):
            x=s[i:i+k]
            if x.count(x[0])==k:
                if ((i==0 or s[i-1]!=x[0]) and (i+k==len(s) or s[i+k]!=x[-1])):
                    return True
        return False        


        