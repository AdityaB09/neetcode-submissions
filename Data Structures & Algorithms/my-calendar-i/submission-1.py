class MyCalendar:
    
    def __init__(self):
        self.cal  = []
        

    def book(self, startTime: int, endTime: int) -> bool:
        self.cal.sort()

        for s,e in self.cal:
            if startTime < e and s < endTime:
                return False
        self.cal.append([startTime, endTime])
        return True

        


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)