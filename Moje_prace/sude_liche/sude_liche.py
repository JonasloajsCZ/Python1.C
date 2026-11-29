cislo = int(input("Zadej cislo: "))  # nacte vstup od uzivatele a prevede ho na cele cislo

if cislo % 2 == 0:             # zjisti, jestli je zbytek po deleni dvema roven nule
    print("Cislo je sude")     # vypise zpravu, pokud je cislo sude
else:                          # provede se, kdyz podminka vyse neplati
    print("Cislo je liche")    # vypise zpravu, pokud je cislo liche