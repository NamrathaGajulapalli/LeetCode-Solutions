class Solution:
    def maxDistance(self, colors: list[int]) -> int:
        maxi=0
        for i in range(len(colors)):
            for j in range(len(colors)):
                if i==j:
                    continue
                if colors[i]!=colors[j]:
                    maxi=max(maxi,abs(i-j))
        return maxi            
                    

        