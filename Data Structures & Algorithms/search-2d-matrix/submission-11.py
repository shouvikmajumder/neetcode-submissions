class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        def search_in_matrix(input_matrix,target) -> bool:
            left,right = 0, len(input_matrix) - 1

            while left <= right: 
                mp = (left + right)//2 

                curr_num = input_matrix[mp]

                if curr_num == target: 
                    return True
                elif curr_num > target: 
                    right = mp - 1
                elif curr_num < target: 
                    left = mp + 1 
            return False


        left, right =0, len(matrix) - 1

        while left <= right:
            
            mp = (left + right) // 2

            current_matrix = matrix[mp]

            start, end = current_matrix[0], current_matrix[-1]

            if target < start: 
                right = mp -1
            elif target > end:
                left = mp + 1 
            
            elif start <= target <= end:        
                return search_in_matrix(current_matrix,target)