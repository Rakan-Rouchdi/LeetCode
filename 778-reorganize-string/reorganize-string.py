class Solution:
    def reorganizeString(self, s: str) -> str:
        from collections import Counter
        import heapq
        count = Counter(s) # count the frequency of the characters in the string
        maxHeap = [[-count, char] for char, count in count.items()] # build an array of pair values which has the count and character and it is negative so it can be used to build a maxheap
        heapq.heapify(maxHeap) # uses a min-heap to build a maxheap using negative numbers

        res = "" # our return string to build the output
        prev = None # last used character currently
        while maxHeap or prev:
            if prev and not maxHeap:
                res = ""
                return res
            count, char = heapq.heappop(maxHeap) 
            # pop the most frequent character

            res += char # add the character to the string
            count += 1 # increment its count (decrease its count)

            # otherwise, if there was a prev character
            # reset it because we just used it
            if prev:
                heapq.heappush(maxHeap, prev)
                prev = None

        
            # if there is still more of the same character set it to prev,
            # so we don't use it again
            if count != 0:
                prev = [count, char]
        return res



        
        