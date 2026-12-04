class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ret = []
        l = 1
        for num in nums:
            ret.append(l)
            l *= num
        
        r = 1
        for i in range(len(nums) - 1, - 1, -1):
            ret[i] *= r
            r *= nums[i]
        return ret


