# Vizitka
jmeno = input("Zadejte Jmeno:").strip()
prijmeni = input("Zadejte příjmení:").strip()
trida = input ("Zadejte třídu:").strip().upper()

cele_jmeno_velke = f"{jmeno} {prijmeni}".upper() 
login = f"{prijmeni.lower()}.{jmeno.lower()}"

print ( login)
print(jmeno, prijmeni, trida)

cele_jmeno_velke = f"{jmeno} {prijmeni}".upper()
login = f"{prijmeni.lower()}.{jmeno.lower()}"
email = f"{login}@spseol.com"
pocet_pismen = len(jmeno) + len(prijmeni)

# Vykresleni vizitky;

cara = "=" * 40
print("\n + cara")
print =(f"{'SKOLNI  VIZITKA' : ^40}") 
print = f(cara)
print(f"{'Jméno a príjmení:':<20'}{cele_jmeno_velke}")
print(f"{'Třída:'<20}{trida}")
print(f"{'Login:'<20}{login}")
print(f"{'Email:'<20}{email}")
print(f"{'Počet Písmen:'<20}{pocet_pismen}")
print(pocet_pismen)