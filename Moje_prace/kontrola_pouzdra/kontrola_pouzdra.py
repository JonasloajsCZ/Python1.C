propiska = input("Máš v pouzdře propisku? (a/n): ").strip().lower()       # načte odpověď pro propisku a převede na malé písmeno
tuzka = input("Máš v pouzdře tužku? (a/n): ").strip().lower()             # načte odpověď pro tužku a převede na malé písmeno

if propiska == "a" and tuzka == "a":                                      # zkontroluje, jestli máš propisku i tužku zároveň
    print("Pouzdro je kompletní, můžeš vyrazit do školy!")                # vypíše potvrzení, když nic nechybí
else:                                                                     # spustí se, když chybí propiska, tužka nebo obojí
    print("Něco ti v pouzdře chybí, radši to ještě doplň.")               # upozorní, že je potřeba pouzdro doplnit