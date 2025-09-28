from faker import Faker 

mike=Faker()

for _ in range(15):
    print(mike.color_name() )
    