class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        sum_ = 0
        n = len(nums)+1



        sum_ = sum(nums)
        sum_default = sum(range(0, n))

        missing_num =  sum_default - sum_
        return missing_num

        