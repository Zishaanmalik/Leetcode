# LeetCode 49 - Group Anagrams
# Group strings that contain the same characters into separate lists.

# Example 1:
# Input: strs = ["eat","tea","tan","ate","nat","bat"]
# Output: [["eat","tea","ate"],["tan","nat"],["bat"]]

# Example 2:
# Input: strs = [""]
# Output: [[""]]

# Example 3:
# Input: strs = ["a"]
# Output: [["a"]]

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dt = {}

        for i in strs:
            x = ''.join(sorted(i))
            dt[x] = dt.get(x, []) + [i]

        return list(dt.values())


# Local testing
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

obj = Solution()
print(obj.groupAnagrams(strs))
