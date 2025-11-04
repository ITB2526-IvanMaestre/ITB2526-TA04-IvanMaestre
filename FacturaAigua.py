"""Calcul de la factura de l aigua"""
#Establim el valor de la quota fixa
quotafixa = 6

#Preguntem pel consum d'aigua del client
consum = int(input("Insereix el teu consum d'aigua en llitres (L): "))

#Calculem la factura segons el seu consum
if(consum)<50:
    print ("Has de pagar", quotafixa, "€")
elif(consum)<=200:
    print ("Has de pagar", consum*0.1, "€")
else:
    print ("Has de pagar", consum*0.3, "€")