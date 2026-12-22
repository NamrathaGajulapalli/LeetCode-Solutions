class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> list[str]:
        k=list(text.split(' '))
        r=[]
        for i in range(len(k)-2):
            if k[i]==first and k[i+1]==second:
                r.append(k[i+2])
        return r        
        