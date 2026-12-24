from collections import Counter, defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # we want to group sets of anagrams which we can encode using a ordered sequence of dict    
        def make_id(word):
            count = [0] * 26
            for c in word: 
                count[ord(c)-ord('a')] += 1
            return tuple(count) 

        batch = defaultdict(list)

        for s in strs: 
            wordId = make_id(s) 
            batch[wordId].append(s)
        ans = []
        
        for key, val in batch.items():
            ans.append(val) 
        return ans 
            
        
      
