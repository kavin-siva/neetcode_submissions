class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        ans, votes = 0, 0
        for val in nums:
            if votes == 0:
                ans = val
            votes += 1 if val == ans else -1
        return ans


        