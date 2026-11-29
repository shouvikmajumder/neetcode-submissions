from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): 
            return ""

        t_dict = Counter(t)
        need = len(t_dict)
        s_dict = defaultdict(int)
        have = 0
        left = 0        

        window = [-1,-1]
        window_length = float("inf")
        for right in range(len(s)):
            char = s[right]
            s_dict[char] += 1 
            if char in t_dict:
                if t_dict[char] <= s_dict[char]:
                    have += 1
            while have == need: 
                # we have a valid substr   
                current_char = s[left]

                current_window = right - left + 1
                if window_length > current_window:
                    window[0],window[1] = left, right
                window_length = min(window_length, current_window)
                
                s_dict[current_char] -= 1 
                if current_char in t_dict and t_dict[current_char] > s_dict[current_char]:
                    have -= 1 
                left += 1
        
        left_idx, right_idx = window
        
        return s[left_idx:right_idx + 1]







