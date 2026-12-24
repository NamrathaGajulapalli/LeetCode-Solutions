class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        c=0
        d={}
        for i in nums:
            if i%2==0:
                if i in d:
                    d[i]+=1
                else:
                    d[i]=1
        for i in d.keys() :
            if d[i]==1:
                return i
        return -1                   


        