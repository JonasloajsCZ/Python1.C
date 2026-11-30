leva_kapsa = "mobil"                   # ulozi obsah leve kapsy
prava_kapsa = "klice"                  # ulozi obsah prave kapsy

volba = input("Kterou kapsu chces zkontrolovat? (leva/prava/obe): ")  # nacte volbu uzivatele

if volba == "leva":                    # vypise jen levou kapsu
    print("V leve kapse mas:", leva_kapsa)
elif volba == "prava":                  # vypise jen pravou kapsu
    print("V prave kapse mas:", prava_kapsa)
elif volba == "obe":                    # vypise obsah obou kapes
    print("Leva kapsa:", leva_kapsa, "| Prava kapsa:", prava_kapsa)
else:                                   # kdyz uzivatel zada neco jineho
    print("Neznama volba")