class Solution(object):
    def majorityElement(self, nums):
        canditate= None
        count = 0
        for num in nums:
            if count == 0:
                canditate =num
            if num == canditate:
                count += 1
            else:
                count -= 1
        return canditate
        
        