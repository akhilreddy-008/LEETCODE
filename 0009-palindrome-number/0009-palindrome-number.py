class Solution:
    def isPalindrome(self, x: int) -> bool:
        n=x
        rem=0
        
        while x>0:
            q=x%10
            rem=rem*10+q
            x=x//10
        return n==rem