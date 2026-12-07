class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # Arrays of length 2 or less already satisfy the "at most twice" rule
        if len(nums) <= 2:
            return len(nums)
        
        # 'k' is the write pointer for the next valid position
        k = 2
        
        for i in range(2, len(nums)):
            # Because nums is sorted, comparing nums[i] with nums[k - 2]
            # ensures we never place more than two copies of any number
            if nums[i] != nums[k - 2]:
                nums[k] = nums[i]
                k += 1
                
        return k
