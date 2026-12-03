class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}

        for i in strs:
            sorted_string = "".join(sorted(i))
            if sorted_string in seen:
                seen[sorted_string].append(i)
            else:
                seen[sorted_string] = [i]

        return sorted(list(seen.values()), key=len)

        