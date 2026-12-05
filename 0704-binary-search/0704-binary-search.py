class Solution(object):
    def search(self, nums, target):
        
    
        l, r = 0, len(nums) - 1
        
        while l <= r:
            # Standard way to find the middle index
            mid = (l + r) // 2 
            
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        
        # This must be outside the while loop
        return -1

        