class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        x=[]
        i=0
        l=len(blocks)
        while i<=l-k:
            x.append(blocks[i:k+i].count('W'))
            i+=1
        if x:
            return min(x)
        else:
            return 0            
                
        