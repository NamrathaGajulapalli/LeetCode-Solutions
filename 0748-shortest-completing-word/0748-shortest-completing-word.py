class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: list[str]) -> str:
        t=''
        r=[]
        for i in licensePlate:
            if i.isalpha():
                t+=i.lower()
        for i in words:
            x=t
            c=0
            for j in i:
                if j in x:
                    c+=1
                    x=x.replace(j,'',1)
            if c==len(t):
                r.append(i)
        if r:        
            return min(r,key=len)

        