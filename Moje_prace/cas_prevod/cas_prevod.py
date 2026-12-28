minuty = float(input("Zadejte čas v minutách: "))                   # načte počet minut jako desetinné číslo minut

if minuty >= 0:                                                     # ověří, že čas není záporný
    sekundy = minuty * 60                                           # převede minuty na sekundy
    hodiny = minuty / 60                                            # převede minuty na hodiny
    print(f"{minuty:.1f} min = {sekundy:.0f} s = {hodiny:.2f} h")   # vypíše obě jednotky přehledně
else:                                                               # spustí se pro záporný vstup
    print("Čas musí být 0 nebo víc.")                               # upozorní na neplatnou hodnotu