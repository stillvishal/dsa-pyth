"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals):
        intervals.sort()
        for i in range(len(intervals)-1):
            if intervals[i][1] <= intervals[i+1][0]:
                continue
            else:
                return False
        return True


a = Solution().canAttendMeetings([(5,8),(9,15)])


class Solution:
    def canAttendMeetings(self, intervals):
        intervals.sort(key=lambda i: i.start)
        for i in range(len(intervals) - 1):
            if intervals[i].end > intervals[i + 1].start:
                return False
        return True