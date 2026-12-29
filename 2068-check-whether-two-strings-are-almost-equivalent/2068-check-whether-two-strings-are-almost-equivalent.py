class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        d1={}
        d2={}
        for i in word1:
            if i in d1:
                d1[i]+=1
            else:
                d1[i]=1
        for i in word2:
            if i in d2:
                d2[i]+=1
            else:
                d2[i]=1
        for i,j in d1.items():
            if i in d2:
                if abs(d1[i]-d2[i])>3:
                    return False
            elif d1[i]>3:
                return False
        for i,j in d2.items():
            if i not in d1:
                if d2[i]>3:
                    return False
        return True                                              
        