"""
Given an array nums of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.


Example 1:

Input: nums = [3,2,3]
Output: 3
Example 2:

Input: nums = [2,2,1,1,1,2,2]
Output: 2
 

Constraints:

n == nums.length
1 <= n <= 5 * 104
-109 <= nums[i] <= 109
 

Follow-up: Could you solve the problem in linear time and in O(1) space?

"""

# link - https://leetcode.com/problems/majority-element/description/

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        check_val = len(nums) // 2
        count = [(elem, nums.count(elem)) for elem in set(nums)]
        # print(max(count)[0])
        # print(*count)
        majority_element = [elem[0] for elem in count if elem[1] > check_val]

        # print(*majority_element,len(majority_element))
        # return max(count)[0] 
        return majority_element[0]