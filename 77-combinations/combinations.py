class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []
        
        def backtrack(start: int, path: List[int]):
            # Base case: combination is complete
            if len(path) == k:
                res.append(path[:])
                return
            
            # Pruning: only loop up to the point where enough numbers remain
            need = k - len(path)
            for i in range(start, n - need + 2):
                path.append(i)
                backtrack(i + 1, path)
                path.pop()  # Backtrack
                
        backtrack(1, [])
        return res