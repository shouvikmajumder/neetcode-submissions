class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        max_area = 0
        stack = [] # idx, height

        for idx in range(len(heights)):
            height = heights[idx]
            left = idx
            while stack and stack[-1][1] > height: 
                stack_idx, stack_height = stack.pop()
                max_area = max(max_area, stack_height * (idx - stack_idx))
                left = stack_idx
            stack.append([left,height])

        for idx , height in stack: 
            max_area = max(max_area, height * (len(heights) - idx))

        return max_area