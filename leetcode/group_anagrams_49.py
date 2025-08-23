"""
"""

# link - https://leetcode.com/problems/group-anagrams/description/

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = defaultdict(list)
        # print(group)
        for word in strs:
            count_w = Counter(word)
            # count_w = {}
            # for char in word:
            #     if char in count_w:
            #         count_w[char] += 1
            #     else:
            #         count_w[char] = 1
            # print(count_w)
            unique_count_w = tuple(sorted(count_w.items()))
            # print(unique_count_w)
            group[unique_count_w].append(word) #same as group[tuple(count_w)] = [word]
            # print(group)
        # print(list(group.values()))
        return list(group.values())

        # res = defaultdict(list)
        # for s in strs:
        #     count = [0] * 26
        #     for c in s:
        #         count[ord(c) - ord('a')] += 1 # ord() gives unicode for any character
        #     print(count)
        #     res[tuple(count)].append(s)
        #     print(res)
        # return list(res.values())