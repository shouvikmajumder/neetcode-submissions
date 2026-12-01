class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        res = [0] * len(temperatures)
        
        stack = []
        
        for idx in range(len(temperatures)):
            current_temp = temperatures[idx]
            
            while stack and stack[-1][1] < current_temp: 
                stack_idx, temp = stack.pop()
                res[stack_idx] = idx - stack_idx

            stack.append([idx,current_temp])
        
        return res