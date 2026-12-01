class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = [] 
        n = len(candidates) 

        def bt(idx, cur_sum, cur_combs):
            if cur_sum > target:
                return 

            if cur_sum == target and cur_combs not in res:
                res.append(cur_combs.copy())
                return 
            
            for i in range(idx, n):
                if i > idx and candidates[i] == candidates[i-1]:
                    continue
                cur_sum += candidates[i]
                cur_combs.append(candidates[i])
                bt(i+1, cur_sum, cur_combs) 
                cur_combs.pop()
                cur_sum-=candidates[i]
        bt(0, 0, [])
        return res