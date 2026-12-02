class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        start = sorted([meeting[0] for meeting in intervals])
        end = sorted([meeting[1] for meeting in intervals])
        rooms = 0
        min = 0
        s, e = 0, 0
        
        while s < len(start):
            if start[s] < end[e]:
                rooms += 1
                s += 1
            else:
                rooms -= 1
                e += 1
            min = max(min, rooms)
            
        
        return min


        