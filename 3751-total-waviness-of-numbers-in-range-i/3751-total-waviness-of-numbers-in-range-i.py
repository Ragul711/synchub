class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        total = 0
        
        for num in range(max(num1, 100), num2 + 1):
            s = str(num)
            prev, curr, nxt = 0, 1, 2
            
            while nxt < len(s):
                if (s[curr] > s[prev] and s[curr] > s[nxt]) or (s[curr] < s[prev] and s[curr] < s[nxt]):
                    total += 1
                prev += 1
                curr += 1
                nxt += 1
                
        return total