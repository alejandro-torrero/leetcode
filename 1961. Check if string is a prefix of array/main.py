class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        for i in range(len(words)):            
            if s[:len(words[i])] == words[i]:
                # Found a coincidence                
                s = s[len(words[i]):]
                print('New s', s)
                if len(s) == 0:
                    return True
            else:
                return False

        return False
    
        

s = "iloveleetcode"
words = ["apples","i", "love", "leetcode" ]

sol = Solution()
print(sol.isPrefixString(s,words))