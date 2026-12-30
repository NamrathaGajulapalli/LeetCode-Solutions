class Solution:
    def convertDateToBinary(self, date: str) -> str:
        l=date.split('-')
        r=''
        for i in l:
            r+=str(bin(int(i))[2:])
            r+='-'
        return r[:len(r)-1]          
        