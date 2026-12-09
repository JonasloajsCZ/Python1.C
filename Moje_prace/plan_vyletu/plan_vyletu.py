km = float(input("Kolik km má výlet? "))                               # načte kilometry a převede text na desetinné číslo
pocasi = input("Počasí (slunce / dest / snih): ").strip().lower()      # načte počasí, ořízne mezery a převede na malá písmena

if pocasi == "dest" and km > 20:                           # ověří, jestli prší A zároveň je trasa delší než 20 km
    print("Radši to odlož nebo vezmi pláštěnku.")          # vypíše varování pro dlouhý výlet v dešti
elif pocasi == "snih":                                     # pokud první neplatilo, zkontroluje, jestli je sníh
    print("Vezmi teplé oblečení a bacha na kluzko.")       # vypíše doporučení na sníh
else:                                                      # spustí se ve všech ostatních případech
    print("Můžeš vyrazit!")                                # vypíše souhlas k výletu