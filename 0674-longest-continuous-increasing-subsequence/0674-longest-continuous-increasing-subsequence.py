class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:
        i=0
        l=len(nums)
        x=[]
        c=1
        while i<l-1:
            if nums[i]<nums[i+1]:
                c+=1
            else:
                x.append(c)
                c=1
            i+=1
        x.append(c)    
        if x:
            return max(x)
        return c             

        