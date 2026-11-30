class Room:
    def __init__(self,room_number,room_type,price):
        self.room_number = room_number
        self.room_type = room_type
        self.price = price
        self.is_available = True
        
    def display_detail(self):
        print(f"""
Room Number: {self.room_number}
Room Type: {self.room_type}
Price per Night: {self.price}
Available: {self.is_available}
""")