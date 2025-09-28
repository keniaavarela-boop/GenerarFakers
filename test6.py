from faker import Faker 

mike=Faker()

for _ in range(5):
    print(mike.job (), mike.name ())

