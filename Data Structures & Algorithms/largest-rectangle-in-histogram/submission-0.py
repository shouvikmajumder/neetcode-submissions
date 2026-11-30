class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0

        for i in range(len(heights)):
            min_height = heights[i]
            for j in range(i + 1, len(heights)): 
                min_height = min(min_height, heights[j])

                current_area = min_height * (j - i + 1)
                individual_max_heights = max(heights[i],heights[j])

                max_area = max(max_area, current_area, individual_max_heights)
        
        return max_area
                


                

