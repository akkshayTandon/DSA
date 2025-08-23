"""
Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".

Example 1:

Input: strs = ["flower","flow","flight"]
Output: "fl"
Example 2:

Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.
 

Constraints:

1 <= strs.length <= 200
0 <= strs[i].length <= 200
strs[i] consists of only lowercase English letters if it is non-empty.

"""

# link - https://leetcode.com/problems/longest-common-prefix/description/

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs) == 1:
            return strs[0]

        # sorted_strs = sorted(strs)
        # max_prefix_length = min([len(elem) for elem in strs])
        prefix = strs[0]
        # print(prefix)
        prefix_length = len(prefix)
        for i in range(1, len(strs)):
            s = strs[i]
            # print(s)
            while prefix != s[0:prefix_length]:
                prefix_length -= 1
                # print(prefix_length)
                if prefix_length == 0:
                    return ""
                prefix = prefix[0:prefix_length]
                # print(prefix)
        return prefix
