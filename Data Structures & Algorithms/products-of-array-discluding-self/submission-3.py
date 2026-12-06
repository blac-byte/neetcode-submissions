class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)
        count = 0
        product = 1

        for num in nums:
            if num != 0:
                product *= num
            else:
                count += 1

        if count>1:
            return [0]*len(nums)
        elif count==1:
            for i in range(len(nums)):
                if nums[i]!=0:
                    output[i] = 0
                else:
                    output[i] = product
            return output
        else:
            for i in range(len(nums)):
                output[i] = product//nums[i]
            return output
