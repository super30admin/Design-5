import heapq

class ParkingLot:
    def __init__(self, total_spaces):
        self.available = list(range(1, total_spaces + 1))
        heapq.heapify(self.available)

        self.occupied = set()

    def park(self):
        if not self.available:
            return None

        # Get the closest available parking space
        space = heapq.heappop(self.available)

        # Mark this space as occupied
        self.occupied.add(space)

        # Return the parking token
        return {"token": space}

    def leave(self, space):
        if space not in self.occupied:
            return False

        # Mark the space as empty and make it available again
        self.occupied.remove(space)
        heapq.heappush(self.available, space)

        return True

    def get_occupied_spaces(self):
        return sorted(self.occupied)


# Example
parking = ParkingLot(5)

print(parking.park())  # {'token': 1}
print(parking.park())  # {'token': 2}
print(parking.park())  # {'token': 3}

print(parking.get_occupied_spaces())  # [1, 2, 3]

parking.leave(2)

print(parking.get_occupied_spaces())  # [1, 3]
print(parking.park())  # {'token': 2}