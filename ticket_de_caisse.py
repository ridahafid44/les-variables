article=input("etrer le nome de l'article:")
prix=float(input("entrer le prix:"))
Quantité=float(input("entrer la Quantité:"))
Remise=float(input("entrer le Remise en %:"))
total=prix*Quantité
Remise=(total*10)/100
payer=total-Remise
print(f"total {total:.2f} dh")
print(f"Remise {Remise:.2f} dh")
print(f"A payer {payer:.2f} dh")