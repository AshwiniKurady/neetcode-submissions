class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) <= 1:
            return True
        else:
            s_cleaned = re.sub(r'[^a-zA-Z0-9]', '', s)
            s_cleaned = s_cleaned.lower()
            i, j = 0, len(s_cleaned) - 1
            while i<j:
                if s_cleaned[i]!=s_cleaned[j]:
                    return False
                i = i+1
                j = j-1
            return True
