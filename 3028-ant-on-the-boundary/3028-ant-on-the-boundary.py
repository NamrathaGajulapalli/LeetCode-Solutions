class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        p=0
        n=0
        c=0
        for i in nums:
            if i<0:
                n+=abs(i)
            else:
                p+=i
            if n==p:
                c+=1
        return c            

                      

        