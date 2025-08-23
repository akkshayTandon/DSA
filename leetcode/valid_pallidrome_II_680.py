"""
Given a string s, return true if the s can be palindrome after deleting at most one character from it.


Example 1:

Input: s = "aba"
Output: true
Example 2:

Input: s = "abca"
Output: true
Explanation: You could delete the character 'c'.
Example 3:

Input: s = "abc"
Output: false
 

Constraints:

1 <= s.length <= 105
s consists of lowercase English letters.
"""

# link - https://leetcode.com/problems/valid-palindrome-ii/description/

class Solution:
    def validPalindrome(self, s: str) -> bool:

        isPallindrome = lambda x: x == x[::-1]
        
        if isPallindrome(s) and (len(s) % 2 != 0):
            return True
        
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]:
                # pass
                return isPallindrome(s[l+1:r+1]) or isPallindrome(s[l:r])
            l += 1
            r -= 1

        return True

    """OPTIMIZATION PROBLEM - time limit exceeded"""
        # for i in range(len(s)):
        #         temp, char = s, s[i]
        #         tempArr = list(temp)
        #         tempArr.pop(i)
        #         tempStr = ''.join(tempArr)
        #         if isPallindrome(tempStr):
        #             return True
        # return False