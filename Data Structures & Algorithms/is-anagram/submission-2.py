class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count1, count2 = {}, {}

        for i, j in zip(s,t):
            count1[i] = 1 + count1.get(i,0)
            count2[j] = 1 + count2.get(j,0)
        
        if count1 == count2:
            return True
        return False