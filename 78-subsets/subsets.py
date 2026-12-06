class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = [[]]
        
        for num in nums:
            # Append the current number to every existing subset
            result += [curr + [num] for curr in result]
            
        return result