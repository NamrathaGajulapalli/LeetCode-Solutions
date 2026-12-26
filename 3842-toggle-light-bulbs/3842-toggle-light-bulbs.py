class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        r=[]
        for i in bulbs:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for i,j in d.items():
            if j%2!=0:
                r.append(i)
        r.sort()
        return r      


        