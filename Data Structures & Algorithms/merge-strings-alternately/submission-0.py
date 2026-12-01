class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l, r = 0, 0
        len1, len2 = len(word1), len(word2)
        answer =""
        flag=True
        while(True):
            if l >= len1:
                break
            
            if r >= len2:
                break
            
            if flag:
                answer+=word1[l]
                flag = False
                l+=1
            elif not flag:
                answer+=word2[r]
                flag=True
                r+=1
        
        while(l < len1):
            answer+=word1[l]
            l+=1
        
        while(r < len2):
            answer+=word2[r]
            r+=1

        return answer            
