class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # 1. Sort by start time to process in order
        intervals.sort(key=lambda x: x.start)
        
        # 2. Min-Heap stores the end times of active meetings
        min_heap = []

        for interval in intervals:
            # 3. Check if the earliest ending meeting is finished
            # If start time >= earliest end time, we can reuse that room
            if min_heap and min_heap[0] <= interval.start:
                heapq.heappop(min_heap) # Remove the finished meeting
            
            # 4. Add the current meeting's end time to the heap
            # If we popped above, this reuses the room. 
            # If we didn't pop, this allocates a new room.
            heapq.heappush(min_heap, interval.end)

        # 5. The heap size represents the total rooms currently allocated
        return len(min_heap)