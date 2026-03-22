from Ingredients import MENU, resources
#Subprogram

def get_order():
    water = resources["water"] 
    milk = resources["milk"]
    coffee = resources["coffee"]
    money = resources["money"]
    user_order = input("What would you like? (espresso/latte/cappuccino):")
    while user_order != "off": 
        drink = MENU[user_order]
        ingredients = drink["ingredients"]
        if user_order == "report":
            print(f"water: {water}ml")
            print(f"milk: {milk}ml")
            print(f"coffee: {coffee}g")
            print(f"money: ${money}")
        drink = MENU[user_order]
        amount_water = drink["ingredients"].get("water", 0)
        amount_coffee = drink["ingredients"].get("coffee", 0)
        amount_milk = drink["ingredients"].get("milk", 0)
        amount_money = drink["ingredients"].get("money", 0)
        #enough resources available?
        #resources needed
        for item in ingredients:
            if resources[item] < ingredients[item]:
                print(f"Sorry, not enough {item}.")
                user_order = "off"
            if resources[item] > ingredients[item]:
                resources[item] -= ingredients[item]
                print(f"Here is your {user_order}, enjoy!")
        user_order = "off"
                    
      
#MAIN program
get_order()