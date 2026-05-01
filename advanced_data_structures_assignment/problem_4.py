import heapq


class TicketBookingSystem:
    def __init__(self):
        self._heap = []
        self._counter = 0

    def add_ticket(self, customer_name, priority):
        heapq.heappush(self._heap, (priority, self._counter, customer_name))
        self._counter += 1

    def process_next(self):
        if not self._heap:
            return None
        _, _, customer_name = heapq.heappop(self._heap)
        print(f"Processing {customer_name}")
        return customer_name

