paid = 0
while 50 - paid > 0:
    pay = int(input(f"Amount Due: {50 - paid}\nInsert Coin: "))
    while pay not in [25, 10, 5]:
        pay = int(input(f"Amount Due: {50 - paid}\nInsert Coin: "))
    paid += pay
    if 50 - paid <= 0:
        print(f"Change Owed: {paid - 50}")
