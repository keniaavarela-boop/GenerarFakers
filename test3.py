from faker import Faker 

mike=Faker()

for _ in range(10):
    print(mike.color(hue='red'))