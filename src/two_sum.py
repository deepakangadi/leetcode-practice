# https://leetcode.com/problems/two-sum/
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        needed: dict[int, int] = {}
        for i, num in enumerate(nums):
            if num in needed:
                return [needed[num], i]
            needed[target - num] = i
        return []
