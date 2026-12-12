# Kontrola baterie mobilu

## Cíl projektu
Cílem programu je podle aktuálního stavu baterie v procentech doporučit, jestli si má uživatel vzít powerbanku, nebo rovnou dát mobil na nabíječku.

## Použité prvky jazyka Python
* **`input()`** – načtení hodnoty z klávesnice od uživatele.
* **Funkce `int()`** – převod zadaného textu na celé číslo, aby s ním šlo matematicky porovnávat.
* **Podmínka `if / elif / else`** – rozdělení do tří stavů podle nabití baterie (50 % a více, 20–49 %, méně než 20 %).
* **Porovnávací operátor `>=`** – ověření, zda je procento baterie větší nebo rovno dané hranici.
* **`print()`** – výpis doporučení do terminálu.