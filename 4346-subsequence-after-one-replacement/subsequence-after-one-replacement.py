class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        # O(n), O(m.n)

        n, m = len(s), len(t)
        R = [m] * (n + 1)
        j = m

        # R-L pass, find right-most occurence of s[i] in t 
        for i in range(n - 1, -1, -1):
            j -= 1
            while j >= 0 and t[j] != s[i]: 
                j -= 1
            R[i] = j

        j = 0

        # L-R pass, find left-most occurence of s[i] in t 
        for i in range(n):

            if j < R[i + 1]: 
                return True
                
            while j < m and t[j] != s[i]: 
                j += 1
            j += 1

        return False