class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charcount = defaultdict(int) #dict for each character and their frequencies
        longest = 0 #longest substring

        l,r = 0,0 
        mostf = 0 #most frequent character
        while r < len(s):
            charcount[s[r]] +=1
            mostf =  max(mostf,charcount[s[r]]) # we get most frequent  
            while (r - l + 1) - mostf > k: #if the amount of characters other than the most freq is more than k then we have to shift
                charcount[s[l]]-=1 #reduce count of whatever is leaving the window
                l+=1 #move window right 1
            longest = max(longest,r-l+1) #update longest every iteration
            r+=1

        return longest


            

            