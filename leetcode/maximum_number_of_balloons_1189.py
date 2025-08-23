"""
Given a string text, you want to use the characters of text to form as many instances of the word "balloon" as possible.

You can use each character in text at most once. Return the maximum number of instances that can be formed.

 

Example 1:



Input: text = "nlaebolko"
Output: 1
Example 2:



Input: text = "loonbalxballpoon"
Output: 2
Example 3:

Input: text = "leetcode"
Output: 0
 

Constraints:

1 <= text.length <= 104
text consists of lower case English letters only.
 

Note: This question is the same as 2287: Rearrange Characters to Make Target String.
"""

# link - https://leetcode.com/problems/maximum-number-of-balloons/

class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        counter = defaultdict(int)
        freq_balloon = Counter("balloon")
        # print(freq_ballon)
        for c in text:
            if c in "balloon":
                counter[c] += 1
        # print(dict(counter) == freq_balloon)

        if('b' not in counter or 'a' not in counter or 'l' not in counter or 'o' not in counter or 'n' not in counter):
            return 0
        else:
            return min(counter['b'], counter['a'], counter['l']//2, counter['o']//2, counter['n'])
            # for k in counter.keys():
                

        # if 
        # characters = set(text)
        # ballon_char = set("ballon")
        # print(characters)

        # if characters != ballon_char:
        #     return False
        
