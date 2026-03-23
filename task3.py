# 3. Given an array of strings strs, group the anagrams together. You can return the answer in any order.
#     An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.
#     Constraints:
#         - 1 <= strs.length <= 104
#         - 0 <= strs[i].length <= 100
#         - strs[i] consists of lowercase English letters.
#     Example 1:
#         - Input: strs = ["eat","tea","tan","ate","nat","bat"]
#         - Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
#     Example 2:
#         - Input: strs = [""]
#         - Output: [[""]]
#     Example 3:
#         - Input: strs = ["a"]
#         - Output: [["a"]]


strs = ["eat","tea","tan","ate","nat","bat"]
# strs = ["a"]


def group_anagrams(strs):

    mapp = {}

    for st in strs:
        k = sorted(st)
        k = ''.join(k)
        if k in mapp:
            mapp[k].append(st)
        else:
            mapp[k] = [st]

    result = []
    for key, value in mapp.items():
        # print(f"key: {key}, value: {value}")
        result.append(value)

    return result

print(group_anagrams(strs))