class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        f=sentence[0]
        for i in range(1,len(sentence)-1):
            if sentence[i]==' ':
                if sentence[i-1]!=sentence[i+1]:
                    return False
        if f==sentence[-1]:
            return True
        else:
            return False                

        