class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # Stores indices of bars in increasing height order
        max_area = 0
        # Add a 0 height at the end to force all remaining bars in the stack to pop
        heights.append(0)
        
        for i, h in enumerate(heights):
            # When we see a bar shorter than the top of the stack, calculate areas
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                # Width extends from the new top of the stack to the current index i
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)
            stack.append(i)
            
        return max_area
