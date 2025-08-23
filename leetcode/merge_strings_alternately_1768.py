"""
You are given two strings word1 and word2. Merge the strings by adding letters in alternating order, starting with word1. If a string is longer than the other, append the additional letters onto the end of the merged string.

Return the merged string.


Example 1:

Input: word1 = "abc", word2 = "pqr"
Output: "apbqcr"
Explanation: The merged string will be merged as so:
word1:  a   b   c
word2:    p   q   r
merged: a p b q c r
Example 2:

Input: word1 = "ab", word2 = "pqrs"
Output: "apbqrs"
Explanation: Notice that as word2 is longer, "rs" is appended to the end.
word1:  a   b 
word2:    p   q   r   s
merged: a p b q   r   s
Example 3:

Input: word1 = "abcd", word2 = "pq"
Output: "apbqcd"
Explanation: Notice that as word1 is longer, "cd" is appended to the end.
word1:  a   b   c   d
word2:    p   q 
merged: a p b q c   d
 

Constraints:

1 <= word1.length, word2.length <= 100
word1 and word2 consist of lowercase English letters.

"""

# link - https://leetcode.com/problems/merge-strings-alternately/description/

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        def merge_alternately(w1, w2):
            i, j = 0, 0
            newStr = ""
            for index in range(len(w1) + len(w2)):
                if (index+1) % 2 != 0:
                    newStr += word1[i]
                    i += 1
                else:
                    newStr += word2[j]
                    j += 1
            return newStr
        
        len_word1 = len(word1)
        len_word2 = len(word2)
        mergedStr = ""

        if len_word1 == len_word2:
            mergedStr = merge_alternately(word1, word2)
        else:
            isGr = len_word1 > len_word2
            if isGr:
                temp_word1 = word1[0:len_word2]
                word_to_append = word1[len_word2:]
                mergedStr = merge_alternately(temp_word1, word2) + word_to_append
            else:
                temp_word2 = word2[0:len_word1]
                word_to_append = word2[len_word1:]
                mergedStr = merge_alternately(word1, temp_word2) + word_to_append
                
        return mergedStr