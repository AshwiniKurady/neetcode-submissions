class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        if not strs:
            return ""

        min_word_len = min(len(s) for s in strs)
        if min_word_len == 0:
            return ""

        i=0
        while i< min_word_len:
            count = 0
            for count in range(len(strs)):
                if count == 0:
                    prefix = strs[count][:i+1]
                else:
                    if strs[count][:i+1]== prefix:
                        continue
                    else:
                        return strs[0][:i]
            i+=1
        return prefix

                
                    