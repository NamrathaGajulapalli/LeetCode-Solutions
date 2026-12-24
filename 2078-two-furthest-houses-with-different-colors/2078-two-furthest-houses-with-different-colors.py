class Solution:
    def maxDistance(self, colors: list[int]) -> int:
        f=colors[0]
        l=colors[-1]
        maxi=0
        for i in range(1,len(colors)):
            if f!=colors[i]:
                maxi=max(maxi,i-0)
        for i in range(len(colors)-1):
            if colors[i]!=l:
                maxi=max(maxi,(len(colors)-1)-i)  
        return maxi          

        # maxi=0
        # for i in range(len(colors)):
        #     for j in range(len(colors)):
        #         if i==j:
        #             continue
        #         if colors[i]!=colors[j]:
        #             maxi=max(maxi,abs(i-j))
        # return maxi            
                    

        