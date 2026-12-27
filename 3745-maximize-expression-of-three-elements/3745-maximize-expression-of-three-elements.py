class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        f=max(nums)
        nums.remove(f)
        s=max(nums)
        t=min(nums)
        return (f+s)-t
        