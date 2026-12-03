class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num<=1:
            return False
        temp=1
        for i in range(2,int(num**0.5) + 1):
            if num%i==0:
                temp+=i
                if i != num // i:
                    temp += num // i
        
        return temp==num