cena = float(input("Zadej cenu nakupu v Kc: "))  # nacte cenu nakupu od uzivatele

if cena >= 2000:                                # pro nakup od 2000 Kc je sleva 20 %
    sleva = 0.20
elif cena >= 1000:                              # pro nakup od 1000 Kc je sleva 10 %
    sleva = 0.10
else:                                           # pod 1000 Kc je sleva 0 %
    sleva = 0.0

vysledna_cena = cena * (1 - sleva)              # vypocita cenu po sleve
print("Sleva:", int(sleva * 100), "%")
print("K uhrade:", round(vysledna_cena, 2), "Kc")