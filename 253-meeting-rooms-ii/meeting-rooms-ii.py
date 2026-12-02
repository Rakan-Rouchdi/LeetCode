class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        # Each meeting is [start, end]. Sort the starts and ends separately
        # so we can check which event happens next.
        # We only need to know when a room is taken or freed, so we don't
        # need to keep track of which start belongs to which end.
        start = sorted([meeting[0] for meeting in intervals])
        end = sorted([meeting[1] for meeting in intervals])

        rooms = 0      # Number of rooms currently in use
        max_rooms = 0  # Most rooms in use at the same time

        s, e = 0, 0    # s points to the next start, e to the next end

        # Keep going while there is a meeting that hasn't started yet.
        # After the last start, the number of occupied rooms can only fall.
        while s < len(start):
            if start[s] < end[e]:
                # The next meeting starts before any ongoing meeting ends.
                # One more room is now occupied, so advance the start pointer.
                rooms += 1
                s += 1
            else:
                # A meeting ends before or exactly at the next start time.
                # Free its room first so a back-to-back meeting can reuse it.
                rooms -= 1
                e += 1

            # Remember the busiest moment, even if rooms are freed later.
            max_rooms = max(max_rooms, rooms)

        return max_rooms

# Time: O(n log n). Sorting dominates. Each pointer advances at most n times.
# Extra space: O(n) for the sorted start and end times.