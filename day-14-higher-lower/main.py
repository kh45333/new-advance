import random
from art import logo, vs
from game_data import data

#TODO 1- Crear la la funcion de el ramdomizer de los Datos y Comparacion.
    #TODO - ingresar en los diccionarios nesteados
    #TODO - mostrar los datos juntos al VS
    #TODO - Compara numero de seguidores
#TODO 2- Crear la funcion de seguir con el dato perdedor.
    #TODO - Usar el perdedor y agregar otro nuevo
#TODO 3- Perder
    #TODO - Funcion de score
    #TODO - volver a jugar
follow = 0

def printer(account):
    """Takes the account data and returns the printable format."""
    account_name = account["name"]
    account_descr = account["description"]
    account_country = account["country"]
    return f"{account_name}, a {account_descr}, from {account_country}"

condition = True
score = 0
print(logo)

segundo = random.choice(data)





while condition:
    primer = segundo
    segundo = random.choice(data)
    primer_follow = primer["follower_count"]
    segundo_follow = segundo["follower_count"]

    print(f"Compare A: {printer(primer)}")
    print(vs)
    print(f"Compare B: {printer(segundo)}")

    chosee = input("WHO HAS MORE FOLLOWER A/B: ").lower()
    if chosee == "a":

        if primer_follow > segundo_follow:
            score += 1
        else:
            condition = False
            print(f"Sorry, that's wrong, Final score: {score}")

    if chosee == "b":
        if segundo_follow < primer_follow:
            condition = False
            print(f"Sorry, that's wrong, Final score: {score}")
        else:
            score += 1


    print("\n" * 20)
