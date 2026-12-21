class Solution:
    def search(self, nums: List[int], target: int) -> int:

        left, right = 0, len(nums) -1 

        while left <= right:
            mp = (left + right) // 2

            if nums[mp] == target: 
                return mp
            #check if one side of the list is sorted and use an else condition if not
            
            if nums[left] <= nums[mp]: 
                if nums[left] <= target < nums[mp]: 
                    right = mp - 1
                else: 
                    left = mp + 1
            else: 
                if nums[mp] < target <= nums[right]: 
                    left = mp + 1 
                else: 
                    right = mp - 1 

        return -1