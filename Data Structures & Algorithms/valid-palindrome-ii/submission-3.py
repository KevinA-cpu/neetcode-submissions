class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        count=0
        while(l<r):
            if s[l] != s[r] and (r-l) > 1:
                if count == 1:
                    print(l, r, s[l], s[r])
                    return False
                
                if s[l+1] == s[r] and l+2 < len(s) and s[l+2] == s[r-1]:
                    print(l, r, s[l], s[r])
                    count+=1
                    l+=2
                    r-=1
                elif s[l] == s[r-1] and l+1 < len(s) and s[l+1] == s[r-2]:
                    print(l, r, s[l], s[r])
                    count+=1
                    l+=1
                    r-=2
                else:
                    print(l, r, s[l], s[r])
                    return False 
            else:
                r-=1
                l+=1
        
        return True
                
                   
            
            