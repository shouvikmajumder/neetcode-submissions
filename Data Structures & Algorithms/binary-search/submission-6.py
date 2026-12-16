class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left,right = 0, len(nums) -1

        while left <= right: 
            mp = (left + right) // 2 
            number = nums[mp]

            if number == target:
                return mp
            elif number > target: 
                right = mp - 1
            elif number < target:
                left = mp + 1 
        
        return -1 
    
            
            
