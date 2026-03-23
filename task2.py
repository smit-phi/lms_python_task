# 2. Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.
#     Constraints:
#         - 1 <= n <= 8
#     Example 1:
#         - Input: n = 3
#         - Output: ["((()))","(()())","(())()","()(())","()()()"]
#         - Example 2:
#     Example 2:
#         - Input: n = 1
#         - Output: ["()"] 


def parenthesis_generator(n):

    def dfs(l, r, string):
        if l > n or r > n or l < r:
            return

        if l == n and r == n:
            result.append(string)
            return

        dfs(l + 1, r, string + '(')
        dfs(l, r + 1, string + ')')


    result = []
    dfs(0, 0, "")
    return result


print(parenthesis_generator(3))