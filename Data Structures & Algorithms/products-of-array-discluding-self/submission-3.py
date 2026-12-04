class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        rarr = []
        rarr.append(1)
        larr = []
        larr.append(1)

        for i in range(1, len(nums)):
            rarr.append(rarr[-1] * nums[i-1])
        for i in range(1,len(nums)):
            larr.append(larr[-1] * nums[len(nums) - i])

        ret = []

        for i in range(len(nums)):
            ret.append(rarr[i] * larr[len(nums) - i - 1])

        return ret
