# Načtení počtu kilometrů od uživatele a převod na desetinné číslo
km = float(input("Zadej kilometry: "))

# Výpočet metrů (1 km = 1000 m)
metry = km * 1000

# Výpis výsledku
print(f"To je {metry} metrů.")