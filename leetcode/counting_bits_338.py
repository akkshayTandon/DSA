"""
Given an integer n, return an array ans of length n + 1 such that for each i (0 <= i <= n), ans[i] is the number of 1's in the binary representation of i.

 

Example 1:

Input: n = 2
Output: [0,1,1]
Explanation:
0 --> 0
1 --> 1
2 --> 10
Example 2:

Input: n = 5
Output: [0,1,1,2,1,2]
Explanation:
0 --> 0
1 --> 1
2 --> 10
3 --> 11
4 --> 100
5 --> 101
 

Constraints:

0 <= n <= 105
 

Follow up:

It is very easy to come up with a solution with a runtime of O(n log n). Can you do it in linear time O(n) and possibly in a single pass?
Can you do it without using any built-in function (i.e., like __builtin_popcount in C++)?
"""

# link - https://leetcode.com/problems/counting-bits/description/

class Solution:
    def countBits(self, n: int) -> List[int]:
        if n == 0:
            return [0]

        def count_one_bits(x):
            if x == 0:
                return 0
            
            count = 0
            while x>0:
                if (x & 1) == 1:
                    count += 1
                x = x >> 1
            return count

        ans = [None] * (n+1)
        # print(ans)

        for i in range(n+1):
            count_one = count_one_bits(i)
            ans[i] = count_one
        
        return ans