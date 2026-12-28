class Solution:
    def balancedStringSplit(self, s: str) -> int:
            c=0
            x=0
            for i in s:
                if i=='R':
                    x+=1
                else:
                    x-=1
                if x==0:
                    c+=1
            return c

          

             

    