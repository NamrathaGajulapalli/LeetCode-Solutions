class Solution:
    def balancedStringSplit(self, s: str) -> int:
            c=0
            x=0
            y=0
            for i in s:
                if i=='R':
                    x+=1
                else:
                    y+=1
                if x==y:
                    c+=1
                    x=0
                    y=0
            return c

          

             

    