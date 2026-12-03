class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        seen1, seen2 = {}, {}

        for i, j in zip(s, t):
            seen1[i] = seen1.get(i, 0) + 1
            seen2[j] = seen2.get(j, 0) + 1

        if seen1 == seen2:
            return True
        return False