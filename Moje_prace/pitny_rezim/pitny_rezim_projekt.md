# Odhad pitného režimu

## Cíl projektu
Cílem programu je spočítat orientační denní množství vody v litrech podle tělesné hmotnosti a zohlednit náročnější pohyb.

## Použité prvky jazyka Python
* **`input()`** – načtení hmotnosti a odpovědi o pohybu z klávesnice.
* **Funkce `float()`** – převod zadané váhy na desetinné číslo.
* **Řetězcové metody `.strip()` a `.lower()`** – odstranění mezer okolo textu a převod na malá písmena.
* **Podmínka `if` a operátor `+=`** – navýšení objemu vody o `0.5` litru při kladné odpovědi na pohyb.
* **f-string s formátováním `:.2f`** – výpis výsledku zaokrouhleného na dvě desetinná místa.
* **`print()`** – výpis doporučení do terminálu.