celkem_stran = int(input("Kolik má kniha celkem stran? "))                          # načte celkový počet stran
precteno = int(input("Kolik stran už máš přečteno? "))                              # načte aktuální pozici v knize
dni = int(input("Za kolik dní ji chceš dočíst? "))                                  # načte cílový počet dní

zbyva_stran = celkem_stran - precteno                                               # spočítá zbývající strany
   
if dni > 0 and zbyva_stran >= 0:                                                    # ověří platné hodnoty před dělením
    stran_na_den = zbyva_stran / dni                                                # spočítá průměrný denní cíl
    print(f"Zbývá {zbyva_stran} stran, čti asi {stran_na_den:.1f} stran denně.")    # vypíše doporučení
else:  # spustí se při neplatném počtu dní nebo záporném zbytku
    print("Zadej počet dní alespoň 1 a nepřekračuj celkový počet stran.")           # upozorní na chybu 