baterie = float(input("Kolik máš teď baterii (%)? "))                         # načte aktuální stav baterie
spotreba_za_hodinu = float(input("Kolik % ubývá za hodinu? "))                # načte odhadovanou spotřebu

if 0 <= baterie <= 100 and spotreba_za_hodinu > 0:                            # ověří platné hodnoty před dělením
    zbyva_hodin = baterie / spotreba_za_hodinu                                # spočítá přibližnou výdrž v hodinách
    print(f"Baterie by měla vydržet přibližně {zbyva_hodin:.1f} h.")          # vypíše odhad na jedno desetinné místo
else:                                                                         # spustí se při chybném vstupu nebo nulové spotřebě
    print("Zadej baterii 0–100 % a spotřebu větší než 0.")                    # upozorní na neplatný vstup