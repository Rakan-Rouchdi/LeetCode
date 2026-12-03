class Solution:
    def isAlienSorted(self, words: list[str], order: str) -> bool:
        dictionary = { c : i for i, c in enumerate(order)}
        # create a dictionary to store every character and its position or rank in the alien dictionary

        for i in range(len(words)-1):
            word1 = words[i] # current word
            word2 = words[i+1] # the word after it
            # length of the current one
            for j in range(len(words[i])):
                # if the current word 
                if j == len(word2):
                    return False
                
                if word1[j] != word2[j]:
                    if dictionary[word1[j]] > dictionary[word2[j]]:
                        return False
                    break
        
        return True


            
        