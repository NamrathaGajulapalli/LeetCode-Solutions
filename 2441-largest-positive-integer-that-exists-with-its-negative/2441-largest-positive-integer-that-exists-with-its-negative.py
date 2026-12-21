class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        x=[]
        for i in nums:
            if i<0 and abs(i) in nums:
                x.append(abs(i))
        if x:
            return max(x)
        else:
            return -1          
        