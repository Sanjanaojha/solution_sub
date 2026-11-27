
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        dp = [0] * len(s)
        max_length = 0

        for i in range(1, len(s)):

            if s[i] == ')':

                if s[i - 1] == '(':
                    dp[i] = 2 + (dp[i - 2] if i >= 2 else 0)

                elif s[i - 1] == ')':
                    previous_length = dp[i - 1]
                    open_index = i - previous_length - 1

                    if open_index >= 0 and s[open_index] == '(':
                        dp[i] = previous_length + 2

                        if open_index > 0:
                            dp[i] += dp[open_index - 1]

                max_length = max(max_length, dp[i])

        return max_length
if __name__ == "__main__":
    solution = Solution()

    s1 = "(()"
    s2 = ")()())"
    s3 = ""

    print("Input:", s1, "Output:", solution.longestValidParentheses(s1))
    print("Input:", s2, "Output:", solution.longestValidParentheses(s2))
    print("Input:", s3, "Output:", solution.longestValidParentheses(s3))
