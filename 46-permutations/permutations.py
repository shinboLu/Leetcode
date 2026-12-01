class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = [] 
        n = len(nums)
        visited = [False] * n

        def bt(cur_comb):
            if len(cur_comb) == n:
                res.append(cur_comb.copy())
                return 
            
            for i in range(n):
                if not visited[i]:
                    cur_comb.append(nums[i])
                    visited[i] = True
                    bt(cur_comb)
                    cur_comb.pop() 
                    visited[i]=False
        bt([])
        return res