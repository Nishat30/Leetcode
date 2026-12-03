class Solution:
    def isPalindrome(self, x: int) -> bool:
        temp=0
        n=x
        while n>0:
            digit= n%10
            temp= temp*10+digit
            n=n//10
        return x==temp 
        
        