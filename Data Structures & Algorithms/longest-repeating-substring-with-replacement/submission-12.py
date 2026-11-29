class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # have the longest substr with the same characters, we can just subtrack the windowlenght and the max character freq
        longest_subtstr_length = 0
        character_tracker = defaultdict(int)

        left = 0 

        for right in range(len(s)):
            character = s[right]
            character_tracker[character] += 1 

            
            window_length = right - left + 1 
            max_character_freq = max(character_tracker.values())

            while (window_length - max_character_freq) > k: 
                character_tracker[s[left]] -= 1
                left += 1

                window_length = right - left + 1 


            longest_subtstr_length = max(longest_subtstr_length,window_length)

        return longest_subtstr_length

