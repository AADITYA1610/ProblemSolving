
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        from collections import Counter

        if len(t) > len(s):
            return ""

        required = Counter(t)
        window = {}

        left = 0
        have = 0
        need = len(required)

        min_len = float("inf")
        result = ""

        for right in range(len(s)):

            char = s[right]
            window[char] = window.get(char, 0) + 1

            # Check whether this character requirement is satisfied
            if char in required and window[char] == required[char]:
                have += 1

            # Shrink window while it is valid
            while have == need:

                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    result = s[left:right + 1]

                left_char = s[left]

                if left_char in required:
                    if window[left_char] == required[left_char]:
                        have -= 1

                window[left_char] -= 1
                left += 1

        return result
