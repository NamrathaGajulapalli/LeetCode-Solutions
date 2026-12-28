class Solution:
    def divisorGame(self, n: int) -> bool:
        c=0
        while n>0:
            n-=1
            c+=1
        if c%2==0:
            return True
        else:
            return False       
        