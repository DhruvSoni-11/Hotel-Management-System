
from models.customer import Customer
from models.room import Room

customer1 = Customer(
    1,
    "Dhruv",
    "9876543210",
    "dhruv@gmail.com"
)

customer2 = Customer(
    2,
    "Rahul",
    "9876501234",
    "rahul@gmail.com"
)

room1 = Room(101, "Single", 1500)
room2 = Room(102, "Double", 2500)

print("===== CUSTOMER DETAILS =====")
customer1.display_detail()
print("----------------------------")
customer2.display_detail()


print("\n===== ROOM DETAILS =====")

room1.display_detail()

print("----------------------------")

room2.display_detail()
