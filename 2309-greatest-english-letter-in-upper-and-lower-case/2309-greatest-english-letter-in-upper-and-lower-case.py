class Solution:
    def greatestLetter(self, s: str) -> str:
        x=[]
        for i in s:
            if i.islower() and i.upper() in s:
                x.append(i.upper())
        if x:
            return max(x)     
        else:
            return ''       

             

                
              


                
