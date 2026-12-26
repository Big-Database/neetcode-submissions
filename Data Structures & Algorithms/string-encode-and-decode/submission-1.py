class Solution:

    def encode(self, strs: List[str]) -> str:
        # It must be the cas that we are constantly jumping from word to word 
        word = ""
        for s in strs: 
            word += str(len(s))+"#"+s
        return word

    def decode(self, s: str) -> List[str]:
        stop = len(s)
        i = 0; 
        ans = []
        print(s)
        while i < stop: 
            j = i 
            while s[j] != "#": 
                j+=1 
            jump = int(s[i:j])
            i = j
            ans.append(s[i+1:i+1+jump])
            i += jump+1; 
        return ans