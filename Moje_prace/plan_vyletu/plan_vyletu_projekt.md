Plánovač výletu v Pythonu

Cíl projektu
Cílem programu je pomoct uživateli rychle se rozhodnout, jestli je vhodné vyrazit na výlet podle délky trasy a aktuálního počasí, a doporučit základní vybavení.

Použité prvky jazyka Python
* **`input()`** – načtení údajů od uživatele z klávesnice (délka výletu v km a aktuální počasí).
* **`float()`** – převod textového vstupu na desetinné číslo, aby bylo možné s kilometry počítat a porovnávat je.
* **Řetězcové metody `.strip()` a `.lower()`** – odstranění přebytečných mezer a převod textu na malá písmena pro snadnější porovnání.
* **Podmínky `if / elif / else`** – rozhodování podle zadaných hodnot (např. kontrola deště v kombinaci s delší trasou, kontrola sněhu a výchozí větev pro ideální počasí).
* **Logický operátor `and`** – spojení dvou podmínek najednou (prší a zároveň je trasa delší než 20 km).
* **Porovnávací operátory `==` a `>`** – ověření shody textu a porovnání délky trasy.
* **`print()`** – výpis výsledného doporučení uživateli do terminálu.