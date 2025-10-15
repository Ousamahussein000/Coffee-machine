import time
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk":0,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 900,
    "milk": 500,
    "coffee": 150,
    "money":0,
}
coinsvalue = {
    "dollar":1.0,
    "quarter" : 0.25,
    "dime" : 0.10,
    "nickle" : 0.05,
    "pennie": 0.01,
}
def check_resources(order):
    order_ing = MENU[order]["ingredients"]
    for res in order_ing:
        if order_ing[res] > resources[res]:
            print(f"Sorry there is not enough {res}.")
            return False
    return True



def calculate_price(order):
    return MENU[order]["cost"]


def money_processing():

    amount_payed=0
    paying_inprocess=True
    while paying_inprocess:
        coins_in=input("Enter the amount you have to pay (dollar/quarter/dime/nickle/pennie.Or enter to continue) : ")
        if coins_in == "quarter":
            amount_payed += coinsvalue["quarter"]
            print(amount_payed)
        elif coins_in == "dime":
            amount_payed += coinsvalue["dime"]
            print(amount_payed)
        elif coins_in == "nickle":
            amount_payed += coinsvalue["nickle"]
            print(amount_payed)
        elif coins_in == "pennie":
            amount_payed += coinsvalue["pennie"]
            print(amount_payed)
        elif coins_in =="dollar":
            amount_payed += coinsvalue["dollar"]
            print(amount_payed)
        else:
            paying_inprocess = False
    return amount_payed
def resources_update(order,payment):
    order_ing = MENU[order]["ingredients"]
    for res in order_ing:
        resources[res]=resources[res]-order_ing[res]
    resources["money"]+=payment


turned_on=True
print("Hi customer what coffee☕ would you like to order ?")
print("__________________MENU__________________")
for item in MENU:
    print(f"{item} : {MENU[item]["cost"]}$")

while turned_on:
    ask_for_order=""
    while ask_for_order not in MENU and ask_for_order!="report" and ask_for_order!="off":
        ask_for_order=input("What would you like?\n(espresso/latte/cappuccino or type off to turn me off and report to check the machine resources): ")

    if ask_for_order=="report":
        print("\n--- Machine Report ---")
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${resources['money']} \n")

    elif ask_for_order in MENU:
        if check_resources(ask_for_order):
            calculation=calculate_price(ask_for_order)
            final_payment=money_processing()
            if final_payment==calculation:
                resources_update(ask_for_order,final_payment)
                print("Preparing your coffee...")
                time.sleep(2)
                print(f"Here is your {ask_for_order} ☕. Enjoy!")
            elif final_payment < calculation:
                print("Sorry that's not enough money. Money refunded.")
            else:
                print(f"Here is {final_payment-calculation} dollars in change")
                resources_update(ask_for_order,calculation)
                print("Preparing your coffee...")
                time.sleep(2)
                print(f"Here is your {ask_for_order} ☕. Enjoy!")
    elif ask_for_order == "off":
        turned_on = False
        print("Turning off the coffee machine. A presto ! 👋")




