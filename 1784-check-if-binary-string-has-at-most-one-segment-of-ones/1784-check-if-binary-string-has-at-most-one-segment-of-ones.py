class Solution:
    def checkOnesSegment(self, s: str) -> bool:
        r=[s[0]]
        for i in range(1,len(s)):
            if s[i-1]==s[i]:
                continue
            else:
                r.append(s[i])
        if r.count('1')==1:
            return True
        return False                


        