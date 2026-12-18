class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in set(nums):
            if int(str(i)[::-1]) not in set(nums):
                return i
        return -1        
        