# LeetCode 8 - String to Integer (atoi)
# Convert a string into a 32-bit signed integer.

# Example 1:
# Input: s = "42"
# Output: 42

# Example 2:
# Input: s = "   -42"
# Output: -42

# Example 3:
# Input: s = "4193 with words"
# Output: 4193

import re

class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.lstrip()

        match = re.match(r'[+-]?\d+', s)

        if not match:
            return 0

        return int(match.group())


# Local testing
s = "   -4193dm44"

obj = Solution()
print(obj.myAtoi(s))