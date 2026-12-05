class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""
        
        need = Counter(t)
        missing = len(t)
        left = 0
        start, end = 0, 0
        
        for right, char in enumerate(s, 1):
            if need[char] > 0:
                missing -= 1
            need[char] -= 1
            
            # When all characters from t are matched
            if missing == 0:
                # Shrink the window from the left as much as possible
                while left < right and need[s[left]] < 0:
                    need[s[left]] += 1
                    left += 1
                
                # Update the minimum window boundaries
                if end == 0 or right - left < end - start:
                    start, end = left, right
                
                # Advance left pointer by 1 to look for the next valid window
                need[s[left]] += 1
                missing += 1
                left += 1
                
        return s[start:end]