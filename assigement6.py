menu_drinks=['coca-cola', 'pepsi','cofe','tea']
menu_cost=[10,20,30,40]
print(menu_drinks)
print(menu_cost)
total=0
while menu_drinks:
    
    order_input=input("What kind of these do you want to order :")
    if order_input=='coca':
        print("This one is cost : 10$")
        total += 10
    elif order_input=='pepsi':
        print("This one is cost : 20$")
        total +=20
    elif order_input=='cofe':
        print("This one is cost : 30$")
        total +=30
    elif order_input == 'tea':
        print("This one is cost : 40$")
        total +=40
    elif order_input == 'checkout':
        # total
        print("Thank You For supporting us!! ")
        print(f"Here is your reciept : {total}$")
        
        