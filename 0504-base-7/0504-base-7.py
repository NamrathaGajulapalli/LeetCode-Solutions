class Solution:
    def convertToBase7(self, num: int) -> str:
        if num==0:
            return '0'
        temp=num
        r=''
        num=abs(num)    
        while num>0:
            r+=str(num%7)
            num//=7       
        if temp<0:
            return '-'+r[::-1] 
        return r[::-1]    

        