# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        if n == 0:
            return 0

        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        covered = 0
        added = 0
        i = 0

        while i < n:
            covered += diff[i]
            if covered == 0:
                added += 1
                if i + 1 < n:
                    covered += diff[i + 1]
                if i + 2 < n:
                    covered += diff[i + 2]
                i += 3
            else:
                i += 1

        return added
