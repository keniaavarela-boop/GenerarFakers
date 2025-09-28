from faker import Faker 

mike=Faker()

for _ in range(3):
    print(mike.credit_card_full())
