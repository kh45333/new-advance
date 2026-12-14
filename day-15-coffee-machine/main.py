from data import *
def coffee_machine():
    #TODO- Print report
    ingredient_var = ["water", "coffer", "milk"]


    #report command
    def report():
        for data in resources:
            print(f"{data}: {resources[data]}")


    #TODO- (espresso/latte/cappuccino Function

    def options(drink):
        resources["water"] -= MENU[drink]["ingredients"]["water"]
        resources["coffee"] -= MENU[drink]["ingredients"]["coffee"]
        if drink == "cappuccino" or drink == "latte":
            resources["milk"] -= MENU[drink]["ingredients"]["milk"]

    #TODO- check resource sufficient?
    def resources_enough(option):

        data = ["espresso", "latte", "cappuccino"]
        for a in ingredient_var:
            for e in data:
                for data in resources:
                    if resources[data] < MENU[e]["ingredients"][a]:
                        return False
                    else:
                        return True

        return None


    #Yes - Continue doing the coffe #No - print sorry
    #TODO- process coin
    coins = {
        "quarters": 0.25,
        "dimes": 0.10,
        "nickles": 0.05,
        "pennies": 0.01,
    }
    count = 0
    def pay(q_question,d_question,n_question,p_question,guess):
        global count
        count = 0
        for i in range(quarters_q):
            count += 0.25
        for i in range(dimes_q):
            count += 0.10
        for i in range(nickles_q):
            count += 0.05
        for i in range(pennies_q):
            count += 0.01
        if count == MENU[guess]["cost"]:
            print(f"Was: {MENU[guess]["cost"]}")
            return True
        if count > MENU[guess]["cost"]:
            total = count - MENU[guess]["cost"]
            print(f"Here is ${round(total,2)} in change.")
            print(f"Here is your {guess}☕️. Enjoy!")
            return True
        elif count < MENU[guess]["cost"]:
            print("insufficient money")
            return False
        return None


    #TODO- check transaction successful

    #TODO- For maintainers of the coffee machine, they can use “off” as the secret word to turn off
    #the machine. Your code should end execution when this happens.


    #TODO- Loop
    should_continue = True
    while should_continue:
        guess = input("What would you like? (espresso/latte/cappuccino:").lower()
        if guess == "off":
            print("BYE ^_^")
            break
        if guess != "report":

            print("Please insert coins")
            quarters_q = int(input("How many Quarters?: "))
            dimes_q = int(input("how many Dimes?: "))
            nickles_q = int(input("how many Nickles?: "))
            pennies_q = int(input("how many Pennies?: "))
            print("\n" * 20)
        def enough():
            if resources_enough(options(guess)) == True:
                return None
            else:
                return False
        if guess == "report":
            report()
            print(f"${round(count,2)}")
        elif guess == "espresso":
            if pay(quarters_q,dimes_q,nickles_q,pennies_q,guess) == True:
                if enough() == False:
                    print("Sorry, enough ingredient")
                    break
        elif guess == "latte":
            if pay(quarters_q,dimes_q,nickles_q,pennies_q,guess) == True:
                if enough() == False:
                    print("Sorry, enough ingredient")
                    break
        elif guess == "cappuccino":
            if pay(quarters_q,dimes_q,nickles_q,pennies_q,guess) == True:
                if enough() == False:
                    print("Sorry, enough ingredient")
                    break
        elif guess == "":
            break


coffee_machine()
