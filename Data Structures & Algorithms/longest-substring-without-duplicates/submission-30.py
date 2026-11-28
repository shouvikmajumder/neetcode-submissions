class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        seen = set()
        left = 0 
        longest_substr_lenght = 0

        for right in range(len(s)):
            char = s[right]

            while s[right] in seen: 
                seen.remove(s[left])
                left += 1

            seen.add(char)
            longest_substr_lenght = max(longest_substr_lenght, (right - left) + 1)

        return  longest_substr_lenght