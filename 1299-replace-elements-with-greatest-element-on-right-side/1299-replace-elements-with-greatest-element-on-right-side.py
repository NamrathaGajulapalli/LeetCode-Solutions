class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        r=[-1]
        maxi=arr[-1]
        for i in range(len(arr)-1,0,-1):
            maxi=max(maxi,arr[i])
            r.append(maxi)
        return r[::-1]    



        