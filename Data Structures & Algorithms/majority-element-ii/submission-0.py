class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        if not nums:
            return []

        cand1, cand2 = None, None
        count1, count2 = 0, 0

        # Pass 1: Find up to two potential candidates
        for num in nums:
            if num == cand1:
                count1 += 1
            elif num == cand2:
                count2 += 1
            elif count1 == 0:
                cand1, count1 = num, 1
            elif count2 == 0:
                cand2, count2 = num, 1
            else:
                count1 -= 1
                count2 -= 1

        # Pass 2: Verify actual counts exceed n // 3
        result = []
        threshold = len(nums) // 3
        for cand in (cand1, cand2):
            if cand is not None and nums.count(cand) > threshold:
                result.append(cand)

        return result

        