class Solution:
    def hasSameDigits(self, s: str) -> bool:
        if len(s)==1:
            return False
        
        while len(s)>2:
            i=1
            t=''
            while i<len(s):
                t+=str((int(s[i-1])+int(s[i]))%10)
                i+=1
            s=t    
        if s[0]==s[1]:
            return True
        return False        

        