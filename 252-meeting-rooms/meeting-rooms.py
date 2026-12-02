class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        # first sort the array on meeting start times
        intervals.sort(key=lambda meeting: meeting[0])

        # a meeting overlaps when one meetings start time is less than another meetings end time
        # and they're always going to be in order

        for i in range(0, len(intervals)-1):
            if intervals[i][1] > intervals[i+1][0]:
                return False
        
        return True
        