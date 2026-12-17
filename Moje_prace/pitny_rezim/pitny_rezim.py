vaha = float(input("Kolik vážíš (kg)? "))  # načte váhu jako desetinné číslo
pohyb = input("Měl jsi dnes náročnější pohyb nebo trénink? (a/n): ").strip().lower()  # normalizuje textovou odpověď

voda_litry = vaha * 0.035  # základní odhad vody v litrech na kilogram tělesné hmotnosti

if pohyb == "a":  # přidá vodu navíc při fyzické aktivitě
    voda_litry += 0.5  # zvýší doporučené množství o půl litru

print(f"Doporučené množství vody dnes je přibližně {voda_litry:.2f} l.")  # vypíše odhad zaokrouhlený na dvě místa