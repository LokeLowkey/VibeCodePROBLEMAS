# ==========================================
# SPOTIFY ADMIN PANEL v0.1 (UNSTABLE)
# Skriven av: Linus (på semester)
# ==========================================
#rad 80 fortsätt
# --- TESTDATA ---
användare = ["Janne", "Linus", "Sara", "Alex"]
användar_åldrar = [27, 24, 19, 31]

låtar = [
    "The Weeknd - Blinding Lights",
    "Avicii - Levels",
    "ABBA - Dancing Queen",
    "Darude - Sandstorm"
]
låt_längder = [200, 199, 230, 225]  # Längd i sekunder

min_spellista = []
min_spellista_längder = []

rabattkoder = {
    "WRAPPED26": 0.8,
    "STUDENT": 0.5,
    "INGEN": 1.0
}

def validera_ny_användare(namn, ålder):
    if not namn or not namn.strip():
        raise ValueError("Namnet kan inte vara tomt!")
    if ålder < 13:
        raise ValueError("Åldern får inte vara mindre än 13.")
    användare.append(namn)
    användar_åldrar.append(ålder)

def beräkna_royalty(antal_spelningar, antal_artister, år):
    assert år >= 2006, "Spotify grundades 2006, ogiltigt årtal"
    if antal_artister == 0:
        raise ZeroDivisionError("Du kan inte dela pengarna med 0!")
    total_pott = antal_spelningar * 0.04
    return total_pott / antal_artister

def visa_användare():
    print("\n--- Registrerade användare ---")
    for i in range(len(användare)):
        print(f"{i}: {användare[i]}")
    try:
        val = int(input("Välj index för att se ålder: "))
        if val < 0:
            raise ValueError("Du kan inte välja ett negativt index.")
        
        print(f"{användare[val]} är {användar_åldrar[val]} år gammal.")
    except ValueError:
        print("Fel, skriv ett positivt heltal tack.")
    except IndexError:
        print("Ogiltigt index, använd någon av dem i listan.")

def skapa_användare():
    try:
        namn = input("Ange namn på ny användare: ")
        ålder = int(input("Ange ålder: "))
        validera_ny_användare(namn, ålder)
        print(f"Användaren {namn} har lagts till!")
    except ValueError:
        print("Kunde inte skapa användare - skriv åldern med heltal och över 13, samt gör ditt användarnamn minst 1 bokstav långt.")

def lägg_till_i_spellista():
    print("\n--- Tillgängliga låtar ---")
    for i in range(len(låtar)):
        print(f"{i}: {låtar[i]} ({låt_längder[i]} sek)")
    
    try:
        val = int(input("Välj låtnummer att lägga till: "))
        if val < 0:
            raise IndexError("Det kan inte vara ett negativt index.")
        
        min_spellista.append(låtar[val])
        min_spellista_längder.append(låt_längder[val])
        print(f"La till '{låtar[val]}' i din spellista.")
    except ValueError:
        print("Fel, skriv ett heltal tack.")
    except IndexError:
        print("Skriv en av index-siffrorna bredvid låtarna.")

def visa_spellista():
    print("\n--- Din spellista ---")
    for i in range(len(min_spellista)):
        print(f"- {min_spellista[i]} ({min_spellista_längder[i]} sek)")
        
    try:
        snitt = sum(min_spellista_längder) / len(min_spellista_längder)
        print(f"Totalt {len(min_spellista)} låtar. Snittlängd: {snitt:.1f} sekunder.")
    except ZeroDivisionError:
        print("Din spellista kan inte vara tom.")

def skapa_ny_låt():
    try:
        titel = input("Ange artist och låttitel: ")
        if not titel or not titel.strip():
            raise ValueError("Låttiteln kan inte vara tom")
        sekunder = int(input("Ange längd i sekunder: "))
        if sekunder <= 0:
            raise ValueError("Sekunder kan inte vara 0 eller negativt noob")
        
        låtar.append(titel)
        låt_längder.append(sekunder)
        print("Låten sparades!")
    except ValueError:
        print("Ogiltig inmatning, kontrollera att låttiteln inte är tom och att antal sekunder är ett positivt heltal.")

def köpa_premium():
    pris = 119
    kod = input("Ange rabattkod (t.ex. STUDENT eller INGEN): ").upper()
    
    try:
        slutpris = pris * rabattkoder[kod]
        print(f"Ditt pris för Spotify Premium blir: {slutpris:.2f} kr/mån.")
    except KeyError:
        print("Den rabattkoden finns inte!")

def hantera_royalty():
    try:
        spelningar = int(input("Antal spelningar: "))
        artister = int(input("Antal artister som delar på låten: "))
        år = int(input("Vilket år gäller utbetalningen? "))
    
        summa = beräkna_royalty(spelningar, artister, år)
        print(f"Utbetalning per artist: {summa:.2f} kr")
    except ValueError:
        print("Använd heltal.")
    except ZeroDivisionError:
        print("Du kan inte dela pengarna med 0!")
    except AssertionError:
        print("Spotify grundades 2006, ogiltigt årtal.")
    

def main():
    while True:
        print("\n=== SPOTIFY ADMIN PANEL v0.1 ===")
        print("1. Visa användare")
        print("2. Registrera ny användare")
        print("3. Lägg till låt i spellista")
        print("4. Visa spellista & snittlängd")
        print("5. Lägg till ny låt i systemet")
        print("6. Köp Premium med rabattkod")
        print("7. Beräkna artist-royalty")
        print("0. Avsluta")
        
        val = input("\nVälj ett alternativ: ")
        
        if val == "1":
            visa_användare()
        elif val == "2":
            skapa_användare()
        elif val == "3":
            lägg_till_i_spellista()
        elif val == "4":
            visa_spellista()
        elif val == "5":
            skapa_ny_låt()
        elif val == "6":
            köpa_premium()
        elif val == "7":
            hantera_royalty()
        elif val == "0":
                print("Stänger ner systemet. Bra jobbat!")
                break
        else:
            print("Ogiltigt menyval, försök igen.")

try:
    main()
except KeyboardInterrupt:
    print("Ha en fortsatt bra dag!")