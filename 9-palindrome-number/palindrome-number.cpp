class Solution {
public:
    bool isPalindrome(int x) {
        int n=x;
        int temp=0;
        while(n>0){
            int digit=n%10;
            n=n/10;
            temp = (long long)temp * 10 + digit;
        }
        if(temp==x) return true;
        else return false;
    }
};