class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()

        if len(nums)==0:
            return 0

        for num in nums:
            if num not in seen:
                seen.add(num)
        
        longest = 0
        count = 0
        for num in seen:
            if num-1 not in seen:
                count = 1
                
                while num+1 in seen:
                    count += 1
                    num += 1
                
                longest = max(longest, count)

        

        return longest
