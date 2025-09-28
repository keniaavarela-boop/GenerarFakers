from faker import Faker 

mike=Faker()

for _ in range(10):
    print(mike.name(), mike.date_of_birth())
    