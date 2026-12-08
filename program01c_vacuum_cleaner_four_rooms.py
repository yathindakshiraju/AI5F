# Program 1 (c): Simple Reflex Vacuum Cleaner Agent - Four rooms (A, B, C, D)
# Yathin Dakshiraju (1BF24CS336) - Artificial Intelligence (23CS5PCAIN), BMSCE

class FourRoomVacuumAgent:
    def __init__(self, initial_location='A', room_status=None):
        # Create 4 rooms A, B, C, D with clean/dirty status
        self.location = initial_location
        self.rooms = room_status if room_status else {
            'A': 'dirty',
            'B': 'dirty',
            'C': 'dirty',
            'D': 'dirty'
        }

    def run(self):
        print(f"Initial State -> Vacuum Position: {self.location}, Rooms: {self.rooms}")

        # while any room is dirty
        while any(status == 'dirty' for status in self.rooms.values()):
            current_room = self.location

            # if current room is dirty then suck dirt and mark clean
            if self.rooms[current_room] == 'dirty':
                print(f"Room {current_room} is dirty. Action: suck dirt.")
                self.rooms[current_room] = 'clean'
                print(f"Marked Room {current_room} as clean.")
            # Movement transitions
            elif current_room == 'A':
                self.location = 'B'
                print("Move right -> B")
            elif current_room == 'B':
                self.location = 'D'
                print("Move down -> D")
            elif current_room == 'D':
                self.location = 'C'
                print("Move left -> C")
            elif current_room == 'C':
                self.location = 'A'
                print("Move up -> A")

        print("Stop. All rooms are clean.")

# Example Usage:
agent_4room = FourRoomVacuumAgent(initial_location='A', room_status={'A': 'dirty', 'B': 'dirty', 'C': 'dirty', 'D': 'dirty'})
agent_4room.run()
