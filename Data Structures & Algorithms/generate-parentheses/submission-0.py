class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        solutions = []

        def backtrack(a, opened, closed):
            if opened + closed == 2 * n:
                solutions.append(a)
                return
            else:
                c = []

                if opened < n:
                    backtrack(a + "(", opened + 1, closed)
                if closed < opened:
                    backtrack(a + ")", opened, closed + 1)

        backtrack("", 0, 0)
        return solutions