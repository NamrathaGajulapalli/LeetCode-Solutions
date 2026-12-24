class Solution:
    def maximumDifference(self, nums: list[int]) -> int:
        maxi=0
        small=nums[0]
        for i in nums:
            if small>i:
                small=i
            maxi=max(maxi,i-small)  
        if maxi>0:
            return maxi
        return -1    
        