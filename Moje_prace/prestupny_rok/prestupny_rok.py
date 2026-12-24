rok = int(input("Zadej rok: "))                                 # načte rok a převede text na celé číslo

if (rok % 4 == 0 and rok % 100 != 0) or (rok % 400 == 0):       # ověří gregoriánské pravidlo přestupného roku
    print(f"Rok {rok} je přestupný.")                           # vypíše kladný výsledek
else:                                                           # spustí se pro běžné roky
    print(f"Rok {rok} není přestupný.")                         # vypíše záporný výsledek