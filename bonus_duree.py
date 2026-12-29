seconde=int(input("entrer la dure:"))
heure=seconde//3600
reste=seconde%3600
minute=reste//60
sec=reste%60
print(f"{heure} heure , {minute} minute , {sec} seconde ")