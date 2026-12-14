email = input("Zadejte svůj email: ").strip()
print("Zadaný email:", email)

if "@" in email and "." and " " not in email:
    print("Email je platný.")
else:
    print("Email není platný. Zkontrolujte, zda obsahuje '@', '.' a neobsahuje mezery. ")