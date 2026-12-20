# LeetCode 128 - Longest Consecutive Sequence
# Find the length of the longest consecutive sequence.

# Example 1:
# Input: nums = [100,4,200,1,3,2]
# Output: 4
# Explanation: [1,2,3,4]

# Example 2:
# Input: nums = [0,3,7,2,5,8,4,6,0,1]
# Output: 9

# Example 3:
# Input: nums = []
# Output: 0

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0

        nums = sorted(nums)
        current = 1
        best = 1

        for i in range(len(nums) - 1):
            if nums[i + 1] - nums[i] == 1:
                current += 1
            elif nums[i + 1] - nums[i] == 0:
                continue
            else:
                current = 1

            best = max(current, best)

        return best


# Local testing
nums = [100, 4, 200, 1, 3, 2]

obj = Solution()
print(obj.longestConsecutive(nums))