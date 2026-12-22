cena = float(input("Zadej původní cenu (Kč): "))                           # načte původní cenu jako desetinné číslo
sleva_procenta = float(input("Zadej slevu v procentech: "))                # načte výši slevy v %

if sleva_procenta >= 0 and sleva_procenta <= 100:                          # ověří, že sleva je v platném rozsahu 0–100 %
    usetreno = cena * (sleva_procenta / 100)                               # spočítá výši slevy v korunách
    nova_cena = cena - usetreno                                            # odečte slevu od původní ceny
    print(f"Ušetříš {usetreno:.2f} Kč, nová cena je {nova_cena:.2f} Kč.")  # vypíše úsporu i konečnou cenu
else:                                                                      # spustí se při zadání neplatného procenta
    print("Sleva musí být mezi 0 a 100 %.")                                # upozorní na chybný vstup