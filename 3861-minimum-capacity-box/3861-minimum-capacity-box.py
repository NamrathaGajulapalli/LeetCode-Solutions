class Solution:
    def minimumIndex(self, capacity: list[int], itemSize: int) -> int:
        small=float('inf')
        a=-1
        for i,v in enumerate(capacity):
            if v>=itemSize:
                if v<small:
                    small=v
                    a=i
        if a>=0:
            return a
        return -1          

       


        