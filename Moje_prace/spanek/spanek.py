usnuti = int(input("V kolik hodin jdeš spát (0-23)? "))                # hodina usnutí
budicek = int(input("V kolik hodin ti zvoní budík (0-23)? "))          # hodina buzení

if not (0 <= usnuti <= 23 and 0 <= budicek <= 23):                     # nejdřív vyřeš chybný vstup
    print("Zadej celé hodiny v rozsahu 0 až 23.")
else:
    hodiny = (budicek - usnuti) % 24 or 24                             # 0 znamená přesně 24 hodin
    print(f"Naspiš přibližně {hodiny} h.")
    if hodiny < 7:
        print("To je docela málo, zkus posunout večerku.")