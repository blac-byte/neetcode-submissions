class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        
        for str in strs:
            sorted_key = "".join(sorted(str))
            if sorted_key not in seen:
                seen[sorted_key] = []
            seen[sorted_key].append(str)

        return list(seen.values())