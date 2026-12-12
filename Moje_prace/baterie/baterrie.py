baterie = int(input("Kolik procent baterie máš na mobilu? "))  # načte číslo a převede text na celé číslo

if baterie >= 50:                                              # ověří, jestli je baterie dost nabitá (50 % a více)
    print("Baterie je v pohodě, nemusíš brát powerbanku.")     # vypíše doporučení pro dostatek baterky
elif baterie >= 20:                                            # zkontroluje střední stav (20 % až 49 %)
    print("Radši si vezmi kabel nebo powerbanku.")             # upozorní na nižší baterii
else:                                                          # spustí se, když je baterie pod 20 %
    print("Honem dej mobil na nabíječku!")                     # varuje před brzkým vybitím