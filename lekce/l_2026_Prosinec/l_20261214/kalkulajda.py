cislo_1 = float(input("Zadejte první číslo:"))
cislo_2 = float(input("Zadejte druhe číslo:"))
operace = input("Zadejte operaci (+,-,*,/):").strip()

match operace:
    case "+" | "plus":
        print(f"\nVysledek: {cislo_1}+{cislo_2} = {cislo_1 + cislo_2}")
    case "-" | "mínus":
             print(f"\nVysledek: {cislo_1}-{cislo_2} = {cislo_1 - cislo_2}")   
    case "*" | "krat":
            print(f"\nVysledek: {cislo_1}*{cislo_2} = {cislo_1 * cislo_2}")
    case "/" | "deleno":
        if cislo_2 == 0:
            print("\nChyba: Dělení nulou není povoleno.")
        else:
            print(f"\nVysledek: {cislo_1}/{cislo_2} = {cislo_1 / cislo_2}")
    case "//":
            if cislo_2 == 0:
                print("\nChyba: Dělení nulou není povoleno.")
            else:
                print(f"\nVysledek: {cislo_1}//{cislo_2} = {cislo_1 // cislo_2}")
