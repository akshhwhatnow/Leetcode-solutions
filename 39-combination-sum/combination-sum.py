
class Solution:
    def combinationSum(self, candidates, target):
        result = []
        current = []

        candidates.sort()

        def backtrack(start, remaining):

            if remaining == 0:
                result.append(current.copy())
                return

            for i in range(start, len(candidates)):

                if candidates[i] > remaining:
                    break

                current.append(candidates[i])

                backtrack(i, remaining - candidates[i])

                current.pop()

        backtrack(0, target)

        return result
