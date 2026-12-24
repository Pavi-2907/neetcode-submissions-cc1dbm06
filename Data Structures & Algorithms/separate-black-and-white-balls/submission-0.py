class Solution:
    def minimumSteps(self, s: str) -> int:
        count = 0
        swap = 0
        for ch in s:
            if ch == '1':
                count+=1
            else:
                swap+=count
        return swap
        
