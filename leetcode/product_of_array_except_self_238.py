"""
Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

You must write an algorithm that runs in O(n) time and without using the division operation.

 

Example 1:

Input: nums = [1,2,3,4]
Output: [24,12,8,6]
Example 2:

Input: nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]
 

Constraints:

2 <= nums.length <= 105
-30 <= nums[i] <= 30
The input is generated such that answer[i] is guaranteed to fit in a 32-bit integer.
 

Follow up: Can you solve the problem in O(1) extra space complexity? (The output array does not count as extra space for space complexity analysis.)
"""

# link - https://leetcode.com/problems/product-of-array-except-self/description/

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [1] * n

        # Calculate prefix products
        prefix = 1
        for i in range(n):
            answer[i] = prefix
            prefix *= nums[i]

        # Calculate suffix products and final result
        suffix = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]

        return answer


        
        
        """A little Confusing"""
        # n = len(nums)
        # left_multi = 1
        # right_multi = 1

        # left_arr = [0] * n
        # right_arr = [0] * n

        # for i in range(n):
        #     j = -i-1 # for reverse indexing
        #     left_arr[i] = left_multi
        #     right_arr[j] = right_multi

        #     left_multi *= nums[i]
        #     right_multi *= nums[j]

        # # print(left_arr)
        # # print(right_arr)
        # return [i*j for i, j in zip(left_arr, right_arr)]


        """ Time Limit Exceeded """
        # temp = []
        # pr = 1
        # for i in range(len(nums)):
        #     n = nums.pop(i)
        #     for t in nums:
        #         pr = pr * t
        #     nums.insert(i, n)
        #     temp.append(pr)
        #     pr = 1
        # return temp
            
        
