jmeno = input("zadejte své jméno: ").strip()
email = input("Zadejte svůj email: ").strip()
heslo = input("Zadejte svoje heslo:").strip()

if not jmeno:
    print("\n Neplatná registrace: Jméno nesmí být prázdné.")
elif " " in jmeno:
    print("\n Neplatná registrace: Jméno nesmí obsahovat mezery.")
elif "@" not in email or "." not in email:
    print("\n Neplatná registrace: E-mail musí obsahovat '@' a '.' ")
elif (delka := len(heslo)) < 8:
    print("\n Neplatná registrace: Heslo musí mít alespn 8 znaků. (Zadané heslo má {delka} znaků.)")
elif jmeno.lower() in heslo.lower():
    print("\n Neplatná registrace: heslo nesmí obsahovat jméno.")
else:
    print("\n Registrace byla úspěšná!")