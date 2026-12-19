import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        left,right = 1, max(piles)

        while left <= right:
            eating_rate = (left + right) // 2
            # now we need to check if the hours are within range
            hours_counter = 0 
            for bananas in piles: 
                hours_counter += math.ceil(bananas/eating_rate)
            
            if hours_counter == h:
                return eating_rate
            elif hours_counter > h: #eating too slow 
                left = eating_rate + 1 
            elif hours_counter < h: #eating too fast
                right = eating_rate - 1
                        
        return left
