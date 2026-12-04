class Solution(object):
    def twoSum(self, nums, target):
        
        h={}
        for i in range (len(nums)):
            diff = target -nums[i]
            if diff in h:
                return [h[diff],i]
            else:
                h[nums[i]] =i

        