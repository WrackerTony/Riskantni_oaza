import random
import math

def kvet_nebo_trn():
    balicek = ['RůŽe', 'Akát', 'Agáve', 'Kaktus']
    body = 1
    while True:
        try:
            gamers = int(input("Zadej počet hráčů: "))
            if (gamers > 10):
                raise Exception("Příliš velké číslo")
            break
        except ValueError as vyjimka:
            print(f"Špatný počet: {vyjimka}")  
        except Exception as e:
            print(f"Neočekávaná chyba: {e}")  
    
    bodyh = []
    for i in range(gamers):
        bodyh.append(0)

    for player in range(gamers):
        print()
        print("Hraje hráč", player+1)
        print()
        
        for q in range(3):
        
            allin = "jj"
            
            while allin == "jj":
            
                move = []
                pairExists = False
                for i in range(3):
                    move.append(random.choice(balicek))
                print(move)
        
                for x in range(0,len(move)):
                    firstCard = move[x]
                    for y in range(x+1,len(move)):
                        secondCard = move[y]
                        if (firstCard == secondCard):
                            body = body * 2
                            pairExists = True
                if (pairExists == False):
                    body = 0
                    allin = "nn"
                print("Počet bodů", body)   
                if body > 1 : allin = input("Chceš pokračovat (jj / nn): ")
                if allin != "jj":
                    print("Skončilo kolo", q + 1)
                    bodyh[player] = bodyh[player] + body
                    body = 1
                else: print()
                
        print(f"Získal jsi {bodyh[player]} bodů")
        print()
    for i in range(gamers):
        print(f"Body hráče {i +1}: {bodyh[i]}")

def flower_jack():
    karty = {2 : "Kopretina", 3 : "Fialka", 5: "Orchidej", 11: "Marihuana"}
    pocetKopretin = 8
    pocetFialek = 8
    pocetOrchideji = 6
    pocetMarihuan = 4

    def vypisKarty(nazevHrace, kartyHrace):
        print(f"{nazevHrace} karty:")
        for karta in kartyHrace: 
            print(f"{karty[karta]} ({karta})")

    balicek = []
    seznam_klicu = list(karty.keys())
    for i in range(pocetKopretin):
        balicek.append(seznam_klicu[0])
    for i in range(pocetFialek):
        balicek.append(seznam_klicu[1])
    for i in range(pocetOrchideji):
        balicek.append(seznam_klicu[2])
    for i in range(pocetMarihuan):
        balicek.append(seznam_klicu[3])
    random.shuffle(balicek)

    hrac = []
    for i in range(2):    
        hrac.append(balicek[0])
        balicek.pop(0)    

    zahradnik = []
    for i in range(2):    
        zahradnik.append(balicek[0])
        balicek.pop(0)

    if sum(zahradnik) == 22:
        print("Vyhrál zahradník... má 2 marihuany")
        return
    if sum(hrac) == 22:
        print("Vyhrál hráč... má 2 marihuany")
        return

    vypisKarty("Tvoje", hrac)

    pokrac = input("Chceš si líznout ještě jednu kartu(ano / ne): ")
    while pokrac == "ano":
        print(f"Lízl jsi {karty[balicek[0]]} za {balicek[0]}")
        hrac.append(balicek[0])
        balicek.pop(0)
        print(f"Dohromady máš {sum(hrac)} bodů")
        if sum(hrac) > 21:
            print("Máš víc než 21, zahradník vyhrál")
            return
        pokrac = input("Chceš si líznout ještě jednu kartu(ano / ne): ")

    vypisKarty("Zahradníkovo", zahradnik)

    while sum(zahradnik) <= sum(hrac):
        print(f"Zahradník si lízl {karty[balicek[0]]} za {balicek[0]}")
        zahradnik.append(balicek[0])
        balicek.pop(0)
        print(f"zahradník má dohromady {sum(zahradnik)} bodů")
        if sum(zahradnik) > 21:
            print("Zahradník má víc než 21, vyhrál jsi")
            return

    if zahradnik > hrac:
        print("Prohrál jsi ... zahradník má vic bodů než ty")
    else:
        print("Vyhrál jsi ... zahradník má méně bodů než ty")

def zeleninova_ruleta():
    zelena = ["Brokolice", "Okurka", "Špenát"]
    cervena = ["Rajče", "Mrkev", "Paprika"]
    zelenina = zelena + cervena
    body = 2000
    print(f"Máš {body} bodů. Zkus získat 10 000")

    while body > 0 and body < 10000:
        vaha = input("Chceš vsadit na barvu(b) nebo na zeleninu(z): ")
        if vaha == "b":
            while True:
                try : 
                    sazka = int(input("Kolik bodů sázíš: "))
                    if sazka > body: 
                        raise Exception("Tolik bodů nemáš")
                    break
                except Exception as e:
                    print(f"Neočekávaná chyba: {e}")
            tip = input("Vsázíš na zelenou(z) nebo na červenou(c): ")
            vec = random.choice(zelenina)
            print(f"Padl/a {vec}")
            vysledek = 'z' if vec in zelena else 'c'

            if vysledek == tip:
                print("Vyhráváš")
                body = body + (sazka * 2)
            else: 
                print("Prohrál jsi")
                body = body - sazka

        if vaha == "z":
            while True:
                try : 
                    sazka = int(input("Kolik bodů sázíš: "))
                    if sazka > body:
                        raise Exception("Tolik bodů nemáš")
                    break
                except Exception as e:
                    print(f"Chyba: {e}")
            print(f"Sazis {sazka}")
            tip = input("Na jakou zeleninu chceš vsadit - Brokolice(b) / Okurka(o) / Špenát(s) / Rajče(r) / Mrkev(m) / Paprika(p)): ") \
                .replace('b', 'Brokolice') \
                .replace('o', 'Okurka') \
                .replace('s', 'Špenát') \
                .replace('r', 'Rajče') \
                .replace('m', 'Mrkev') \
                .replace('p', 'Paprika')
            
            vec = random.choice(zelenina)
            print(f"Padl/a {vec}")
            if vec == tip:
                print("Vyhráváš")
                body = body + sazka * 5
            else :
                print("Prohrál jsi")
                body = body - sazka

        print(f"Máš {body} bodů")

    if body == 0:
        print("Vše jsi prohrál")
    elif body >= 10000:
        print("Gratuluji, překročil jsi 10 000 bodů")

def ovocna_sibenice():
    ovoce = [
    "jablko", "banán", "pomeranč", "hruška", "kiwi", "mango",
    "broskev", "ananas", "jahoda", "malina", "borůvka", "třešeň", "švestka", "meloun",
    "limetka", "citron", "kokos", "papája", "granát"
    ]


    slovo = ovoce[random.randint(0, len(ovoce) - 1)]
    cipher = "+" * len(slovo)
    print(cipher)


    for j in range(0, len(slovo) * 2):
        znak = input("zadej znak: ")
        if znak in slovo:
            for i in range(0, len(slovo)):
                if slovo[i] == znak:
                    cipher = cipher[:i] + znak + cipher[(i + 1):]
                    print(cipher)
        if "+" not in cipher:
            print("vyhral jsi")
            break
            
    if "+" in cipher:
        print("Prohral jsi")

while True:
    print("""

Vítejte v Riskantní oáze, kde květiny nejen kvetou, ale také přinášejí štěstí a zábavu.
Vyberte hru, která Vás zavede do světa plného barev a vzrušení: 
    1 - Poupě nebo trn
    2 - Květinový Jack
    3 - Zeleninová ruleta
    4 - Ovocná šibenice
    5 - Konec
    """)
    game = input("Zadejte číslo: ").strip()
    if game == "1":
        kvet_nebo_trn()
    elif game == "2":
        flower_jack()
    elif game == "3":
        zeleninova_ruleta()
    elif game == "4":
        ovocna_sibenice()
    else:
        print("Odcházíte do pouště... Doufám, že jste si to užil")
        break
    input("Stiskni Enter pro pokračování")
    