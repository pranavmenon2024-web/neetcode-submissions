class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #check if amount of charachters are equal, if not can return false immediately 
        if len(s)!=len(t):
            return False
        #initialize hashmaps to count letter frequency for both strings
        seen_s={}
        seen_t={}
        #loop through both to get character frequency
        for letter in s:
            if letter in seen_s:
                seen_s[letter]+=1
            else:
                seen_s[letter]=1
        for letter in t:
            if letter in seen_t:
                seen_t[letter]+=1
            else:
                seen_t[letter]=1
        #compare character frequency, if equal can return true else return false
        if seen_t==seen_s:
            return True
        return False