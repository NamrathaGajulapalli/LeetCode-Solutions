class Solution:
    def maximumValue(self, strs: list[str]) -> int:
        r=[]
        for i in strs:
            if i.isdigit():
                r.append(int(i))
            else:
                r.append(len(i))
        return max(r)        
        