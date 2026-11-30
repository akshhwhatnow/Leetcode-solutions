
class Solution:
    def permuteUnique(self, nums):
        result = []
        current = []
        used = [False] * len(nums)

        nums.sort()

        def backtrack():

            if len(current) == len(nums):
                result.append(current.copy())
                return

            for i in range(len(nums)):

                if used[i]:
                    continue

                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue

                current.append(nums[i])
                used[i] = True

                backtrack()

                current.pop()
                used[i] = False

        backtrack()

        return result
