rozpocet = float(input("Kolik máš u sebe peněz (Kč)? "))         # načte dostupný rozpočet jako číslo
cena = float(input("Kolik stojí vybraná věc (Kč)? "))            # načte cenu věci jako číslo

if rozpocet >= cena:                                             # ověří, jestli peníze stačí nebo přesně vyjdou
    zbytek = rozpocet - cena                                     # spočítá, kolik peněz ti zbyde
    print(f"V pohodě to koupíš, zbyde ti {zbytek:.2f} Kč.")      # vypíše kladný výsledek a zbytek
else:                                                            # spustí se, když peníze nestačí
    chybi = cena - rozpocet                                      # spočítá, kolik peněz ještě chybí
    print(f"Na to ti ještě chybí {chybi:.2f} Kč.")               # vypíše, kolik chybí do zaplacení