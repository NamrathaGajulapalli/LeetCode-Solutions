class Solution:
    def secondHighest(self, s: str) -> int:
        r=set()
        for i in s:
            if i.isdigit():
                r.add(i)
        if r:        
            l=max(r)
            r.remove(l) 
        if r:    
            return int(max(r))
        return -1    
        