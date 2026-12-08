# Program 1 (b): Simple Reflex Vacuum Cleaner Agent - Two rooms (A, B)
# Yathin Dakshiraju (1BF24CS336) - Artificial Intelligence (23CS5PCAIN), BMSCE

class TwoRoomVacuumAgent:
    def __init__(self, initial_location='A', room_status=None):
        # Initialise location of vacuum cleaner and status of Room A and Room B
        self.location = initial_location
        self.rooms = room_status if room_status else {'A': 'dirty', 'B': 'dirty'}

    def run(self):
        print(f"Initial State -> Location: {self.location}, Rooms: {self.rooms}")

        # while Room A or Room B is dirty do
        while self.rooms['A'] == 'dirty' or self.rooms['B'] == 'dirty':
            current_room = self.location

            # if current room is dirty then
            if self.rooms[current_room] == 'dirty':
                print(f"Room {current_room} is dirty. Suck the dirt.")
                self.rooms[current_room] = 'clean'
                print(f"Marked Room {current_room} cleaned.")
            else:
                # else if current location is A -> move to room B, else -> move to room A
                if self.location == 'A':
                    self.location = 'B'
                    print("Move to room B.")
                else:
                    self.location = 'A'
                    print("Move to room A.")

        print("Stop. All rooms are clean.")

# Example Usage:
agent = TwoRoomVacuumAgent(initial_location='A', room_status={'A': 'dirty', 'B': 'dirty'})
agent.run()
