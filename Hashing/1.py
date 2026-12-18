# LeetCode 1 - Two Sum
# Find two indices whose corresponding numbers add up to target.

# Example 1:
# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]

# Example 2:
# Input: nums = [3,2,4], target = 6
# Output: [1,2]

# Example 3:
# Input: nums = [3,3], target = 6
# Output: [0,1]

from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = {}

        for i in range(len(nums)):
            need = target - nums[i]

            if need in mp.keys():
                return [mp[need], i]

            mp[nums[i]] = i

        return []


# Local testing
nums = [2, 7, 11, 15]
target = 9

obj = Solution()
print(obj.twoSum(nums, target))
