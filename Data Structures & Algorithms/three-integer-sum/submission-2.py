class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        ret = []
        idx = {}
        for i, num in enumerate(nums):
            idx[num] = i
        i = 0
        while i < len(nums):
            if nums[i] > 0:
                break
            j = i + 1
            while j < len(nums):
                target = -(nums[i] + nums[j])
                if target in idx and idx[target] > j:
                    ret.append([nums[i],nums[j],nums[idx[target]]])
                # elif target > 0:
                #     break
                j = idx[nums[j]] + 1
            i = idx[nums[i]] + 1
        return ret