class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        digitsum=0
        squaresum=0
        temp1=n
        while temp1>0: 
            d=temp1%10
            digitsum+=d
            squaresum+=d**2
            temp1=temp1//10
        if (squaresum-digitsum)>=50:
            return True
        else:
            return False        

        