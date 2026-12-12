znamka1 = float(input("Zadej první známku: "))        # načte první známku jako desetinné číslo
znamka2 = float(input("Zadej druhou známku: "))       # načte druhou známku jako desetinné číslo
znamka3 = float(input("Zadej třetí známku: "))        # načte třetí známku jako desetinné číslo

prumer = (znamka1 + znamka2 + znamka3) / 3            # spočítá průměr ze tří známek

print(f"Průměr známek je: {prumer:.2f}")              # vypíše průměr zaokrouhlený na dvě desetinná místa