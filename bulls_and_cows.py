"""
projekt_2.py: Druhý projekt do Engeto Online Python Akademie

author: Barbora Rašticová
email: rasticova.barbora@seznam.cz
"""
# import modulu pro generování náhodných čísel 
import random

def vytvor_nahodne_cislo():
    """Vytvoří čtyřciferné unikátní náhodné čílo, které nesmí začínat nulou"""

    # vygeneruje seznam 4 unikátních číslic 
    nahodne_cislo = random.sample(range(0, 10), 4)

    # pokud je první číslice 0, nahradí ji jinou (1-9), která se zatím nevyskytuje 
    if nahodne_cislo[0] == 0: 
        nove_cislo = random.randint(1, 9)
        while nove_cislo in nahodne_cislo:
            nove_cislo = random.randint(1, 9)
        nahodne_cislo[0] = nove_cislo
    
    # vrátí číslo převedené na řetězec
    return "".join(map(str,nahodne_cislo))


def over_vstup(vstup):
    """Ověří, zda vstup uživatele splňuje požadavky (4 cifry, unikátní, nezačíná nulou, jen čísla).
       Vrací chybovou hlášku (string), pokud podmínky nejsou splněny, jinak vrací None """
   
    if len(vstup) != 4: 
        return "Entered number is not 4 digits..."
    elif len(vstup) != len(set(vstup)): 
        return "Entered number contains duplicates..."
    elif not vstup.isdigit(): 
        return "You entered a non numeric characters.."
    elif int(vstup[0]) == 0: 
        return "Entered number starts with zero..."
    return None
    

def vypocitej_bulls_cows(vstup, cislo):
    """Spočítá bulls (správná čísla na správném místě) a cows (správná čísla na špatném místě)."""
    bull = 0    # počet správných číslic na správné pozici
    cow = 0     # počet správných číslic na špatné pozici

    # porovnání každé číslice z uživatelského vstupu s náhodně vygenerovaným tajným číslem
    for i in range(4):
        if vstup[i] == cislo[i]:
            bull += 1
        if vstup[i] in cislo:
            cow +=1
    
    # vrátí počet bulls a cows 
    return bull, (cow - bull)

def bulls_and_cows():
    '''Hlavní funkce hry, která: 
        - přivítá hráče
        - vygeneruje tajné číslo
        - opakovaně vyžaduje odhady, dokud hráč netrefí celé číslo
        - po každém pokusu zobrazí počet bulls a cows
        - nakonec vrátí počet pokusů
    '''

    print('''Hi there!
-----------------------------------------------
I've generated a random 4 digit number for you, 
Let's play a bulls and cows game.
-----------------------------------------------''')

    # vytvoření tajného čtyřciferného čísla 
    cislo = vytvor_nahodne_cislo()
    pocet_odhadu = 0 #počítání počtu odhadů uživatele
    vstup = ""

    print("Enter a number:")

    # Hlavní herní smyčka - běží dokud hráč netrefí správné číslo
    while vstup != cislo:
        pocet_odhadu +=1
        print("-----------------------------------------------")

        # načte vstup od uživatele
        vstup = input(">>> ")

        # ověří správnost vstupu
        chyba = over_vstup(vstup)
        if chyba:
            print(chyba)
            continue    # přejde na další iteraci, pokud vstup není validní

        # spočítá bulls and cows a vypíše výsledek 
        bull, cow = vypocitej_bulls_cows(vstup, cislo)
        print(bull, "bull" if bull == 1 else "bulls", ",", cow, "cow" if cow == 1 else "cows")

    # po správném uhodnutí čísla vrací počet pokusů
    return pocet_odhadu

 #-------------------------------------------------------------------------------
 # Spuštění hry 
 # ------------------------------------------------------------------------------   

 # zavolá hlavní herní funkci
pocet = bulls_and_cows()

# výppis závěrečné gratulace a uhodnutí
print(" ")  
print("Correct, you've guessed the right number")
print("in", pocet, "guesses!")
print("-----------------------------------------------")
print("That's amazing!")

   






    








