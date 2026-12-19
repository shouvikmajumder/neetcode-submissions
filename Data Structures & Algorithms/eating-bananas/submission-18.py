import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        left,right = 1, max(piles)

        min_eat_speed = float('inf')

        while left <= right:
            eating_rate = (left + right) // 2
            # now we need to check if the hours are within range

            current_hours = 0
            for i in piles: 
                current_hours += math.ceil(i / eating_rate)      

            print(f"CURRENT HOURS {current_hours}")
            # we are trying to look for the slowest(smalled eating rate)
            if current_hours <= h : 
                print("hi")
                min_eat_speed = min(min_eat_speed, eating_rate)
                right = eating_rate - 1
            else:
                left = eating_rate + 1 
        
        return min_eat_speed
