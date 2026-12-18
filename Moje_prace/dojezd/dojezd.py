dostupny_cas = int(input("Za kolik minut ti jede spoj nebo začíná hodina? "))     # načte zbývající čas v minutách
cas_cesty = int(input("Kolik minut trvá cesta? "))                                # načte délku cesty v minutách

if cas_cesty <= dostupny_cas:                                                     # ověří, jestli cestu stihneš včas
    rezerva = dostupny_cas - cas_cesty                                            # spočítá časovou rezervu
    print(f"Stihneš to, máš rezervu {rezerva} min.")                              # vypíše kladný výsledek
else:                                                                             # spustí se, když cesta trvá déle než dostupný čas
    zpozdeni = cas_cesty - dostupny_cas                                           # spočítá, o kolik minut bys nestihl přijít
    print(f"Nestihneš to, chybí ti {zpozdeni} min.")                              # vypíše upozornění