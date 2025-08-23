"""
Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.

 

Example 1:

Input: ransomNote = "a", magazine = "b"
Output: false
Example 2:

Input: ransomNote = "aa", magazine = "ab"
Output: false
Example 3:

Input: ransomNote = "aa", magazine = "aab"
Output: true
 

Constraints:

1 <= ransomNote.length, magazine.length <= 105
ransomNote and magazine consist of lowercase English letters.
"""

# link - https://leetcode.com/problems/ransom-note/description/

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        letters = Counter(magazine)

        # for letter in ransomNote:
        #     if letter in magazine:
        #         letters[letter] += 1
        #     else:
        #         letters[letter] = 1
        
        for i in ransomNote:
            if i not in letters: 
                return False
            if letters[i] == 1: 
                del letters[i]
            else: 
                letters[i] -= 1
        
        return True