class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c=0
        d={}
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        if len(d)<=k:
            return 0        
        x=len(d)-k
        for j in sorted(d.values()):
            if x>0:
                c+=j
                x-=1
            else:
                break    
        return c    
        

        