"""
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

An anagram is a word or phrase formed by rearranging the letters of a different word or phrase, using all the original letters exactly once.

Example 1:

Input: s = "anagram", t = "nagaram"

Output: true

Example 2:

Input: s = "rat", t = "car"

Output: false


Constraints:

1 <= s.length, t.length <= 5 * 104
s and t consist of lowercase English letters.
 

Follow up: What if the inputs contain Unicode characters? How would you adapt your solution to such a case?

"""

# link - https://leetcode.com/problems/valid-anagram/description/

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if(len(s) != len(t)):
        #     return False
        
        # list_s = list(s)
        # list_t = list(t)

        # set_s = set(list_s)
        # set_t = set(list_t)

        # if(set_s != set_t):
        #     return False

        # count_s = [(c,list_s.count(c)) for c in set_s]
        # count_t = [(c,list_t.count(c)) for c in set_t]

        # result =  sorted(count_s) == sorted(count_t)
        # return result

        count_s = {}
        count_t = {}
    
        for char in s:
            if char in count_s:
                count_s[char] += 1
            else:
                count_s[char] = 1
            
        for char in t:
            if char in count_t:
                count_t[char] += 1
            else:
                count_t[char] = 1
            
        return count_s == count_t