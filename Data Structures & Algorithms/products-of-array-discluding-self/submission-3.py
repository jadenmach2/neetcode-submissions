class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros, prd = 0, 1
        
        for n in nums:
            if n == 0:
                zeros += 1
                if zeros > 1:
                    return [0] * len(nums)
            else:
                prd *= n

        res = []
        for n in nums:
            if n == 0:
                res.append(prd)
            elif zeros:
                res.append(0)
            else:
                res.append(prd//n)

        return res
        