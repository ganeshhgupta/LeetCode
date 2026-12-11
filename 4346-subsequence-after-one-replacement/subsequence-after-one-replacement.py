class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        # O(n + m), O(n)

        n, m = len(s), len(t)

        # R[i] = latest index in t where s[i:] can start matching
        #        (greedy, right-most matches); negative = impossible
        # R[n] = m: the empty suffix starts at the end of t
        R = [m] * (n + 1)
        j = m
        for i in range(n - 1, -1, -1):
            j -= 1
            # right-most s[i] strictly before where s[i+1] matched
            while j >= 0 and t[j] != s[i]:
                j -= 1
            R[i] = j

        # j = next free index in t after greedily matching s[:i]
        j = 0
        for i in range(n):
            # Try replacing s[i]: s[:i] uses t[:j], s[i+1:] uses t[R[i+1]:]
            # If t[j : R[i+1]] has at least one slot, s[i] can take it
            # (this also covers zero replacements: s[i] replaced by itself)
            if j < R[i + 1]:
                return True
            # left-most s[i] at or after j (if none, j goes past m and every later check fails)
            while j < m and t[j] != s[i]:
                j += 1
            j += 1

        return False