class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        t = []
        for char in s:
            if char.isalnum():
                t.append(char.lower())


        if t[::] == t[::-1]:
            return True
        return False