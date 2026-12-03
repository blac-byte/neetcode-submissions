class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        result_list = []

        for i in nums:
            if i in seen:
                seen[i] += 1
            else:
                seen[i] = 1


        sorted_dict = dict(sorted(seen.items(), key=lambda item: item[1], reverse=True))
        sorted_list = list(sorted_dict.keys())

        return sorted_list[:k]

