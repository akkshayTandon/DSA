"""
Given an integer array of size n, find all elements that appear more than ⌊ n/3 ⌋ times.

 

Example 1:

Input: nums = [3,2,3]
Output: [3]
Example 2:

Input: nums = [1]
Output: [1]
Example 3:

Input: nums = [1,2]
Output: [1,2]
 

Constraints:

1 <= nums.length <= 5 * 104
-109 <= nums[i] <= 109
 

Follow up: Could you solve the problem in linear time and in O(1) space?
"""

# link - https://leetcode.com/problems/majority-element-ii/description/

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        occurence = len(nums) // 3

        count = Counter(nums)
        # print(dict(count))

        keys_to_del = [key for key, value in count.items() if value <= occurence ]
        for key in keys_to_del:
            del count[key]
            # print(key, value)
        
        return list(count.keys())