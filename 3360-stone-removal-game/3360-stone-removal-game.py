class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n<10:
            return False
        else:
            c=1
            n=n-10    
        temp=9
        while n>=temp:
            n-=temp
            temp-=1
            c+=1
        if c%2!=0:
            return True
        return False        



        