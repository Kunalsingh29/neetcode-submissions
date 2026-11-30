class Solution:
    def countBits(self, n: int) -> list[int]:
        # I do understand the logic of dividing by 2 and using the modulo. 

        counter = [0]
        for num in range(1, n+1):
            res = counter[num>>1] + num%2
            counter.append(res)
        return counter
        