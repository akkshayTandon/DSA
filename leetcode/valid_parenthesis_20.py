"""
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

An input string is valid if:

Open brackets must be closed by the same type of brackets.
Open brackets must be closed in the correct order.
Every close bracket has a corresponding open bracket of the same type.
 

Example 1:

Input: s = "()"

Output: true

Example 2:

Input: s = "()[]{}"

Output: true

Example 3:

Input: s = "(]"

Output: false

Example 4:

Input: s = "([])"

Output: true

 

Constraints:

1 <= s.length <= 104
s consists of parentheses only '()[]{}'.

"""

#  link - https://leetcode.com/problems/valid-parentheses/description/

class Solution:
    def isValid(self, s: str) -> bool:
        if s[0] in [')', ']', '}']:
            return False
        
        stack = []

        for i in range(len(s)):
            if s[i] in ['(', '[', '{']:
                stack.append(s[i])
            if s[i] in [')', ']', '}']:
                roundb = (len(stack) != 0) and (stack[-1] == '(' and s[i] == ')')
                squareb = (len(stack) != 0) and (stack[-1] == '[' and s[i] == ']')
                curlyb = (len(stack) != 0) and (stack[-1] == '{' and s[i] == '}')

                if (roundb) or (squareb) or (curlyb):
                    stack.pop()
                else:
                    return False
        # return True
        return len(stack) == 0