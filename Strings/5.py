# LeetCode 5 - Longest Palindromic Substring
# Find the longest palindromic substring in a given string.

# Example 1:
# Input: s = "babad"
# Output: "bab"
# Explanation: "aba" is also a valid answer.

# Example 2:
# Input: s = "cbbd"
# Output: "bb"

class Solution:
    def longestPalindrome(self, s: str) -> str:
        def expand(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return r - l - 1

        start = 0
        best = 0

        for i in range(len(s)):
            e = expand(i, i)
            o = expand(i, i + 1)

            current = max(e, o)

            if current > best:
                best = current
                start = i - ((best - 1) // 2)

        return s[start:start + best]


# Local testing
s = "babad"

obj = Solution()
print(obj.longestPalindrome(s))