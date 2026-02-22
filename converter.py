"""Mērķis: nostiprināt konstanšu lietošanu, aritmētiskos operatorus un f-string formatēšanu.
Izveido converter.py, kas konvertē:
• Kilometrus ↔ jūdzes (1 km = 0.621371 mi)
• Kilogramus ↔ mārciņas (1 kg = 2.20462 lb)
• Litrus ↔ galonus (1 L = 0.264172 gal)
• Dolāri ↔ Eiro (1 $ = 0.84235020 €)
Prasības:
• Konversijas koeficientus glabā kā konstantes (nosaukumi ar LIELAJIEM_BURTIEM, 
piem., KM_TO_MI = 0.621371)
• Lietotājs ar input() izvēlas konversijas tipu un virzienu, ievada vērtību
• Rezultātu formatē ar f-string un 2 decimālzīmju precizitāti (:.2f)
• Apstrādā nepareizu ievadi (kas nav skaitlis) ar informatīvu paziņojumu"""

KM_TO_MI = 0.621371
KG_TO_LB = 2.20462
L_TO_GAL = 0.264172
DOL_TO_EUR = 0.84235020

print("------Konvertētājs-------")

print("1. Kilometri <-> Jūdzes")
print("2. Kilogrami <-> Mārciņas")
print("3. Litri <-> Galoni")
print("4. Dolāri <-> Eiro")

izvele = input("Izvēlies darbību no 1-4: ")
if izvele == "1":
    izvele2 = input("Izvēlies a) Kilometri uz jūdzēm vai b) jūdzes uz kilometriem: ")

    if izvele2 == "a":
        kil = input("Ievadi kilometru daudzumu: ")

        if kil.replace('.', "", 1).isdigit():
            km = float(kil)
            mi = km * KM_TO_MI
            print(f"{km} kilometri ir {mi:.2f} jūdzes." )
        else:
            print("lūdzu ievadi veselu skaitli vai daļskaitli, mēģini vēlreiz")
        
    elif izvele2 == "b":
        mil = input("Ievadi jūdžu daudzumu: ")
        if mil.replace('.', "", 1).isdigit():
            mi = float(mil)
            km = mi / KM_TO_MI
            print(f"{mi} jūdzes ir {km:.2f} kilometri.")
        else:
            print("lūdzu ievadi veselu skaitli vai daļskaitli, mēģini vēlreiz")

if izvele == "2":
    izvele2 = input("Izvēlies a) kilogrami uz mārciņām vai b) mārciņas uz kilogramiem: ")

    if izvele2 == "a":
        kilograms = input("Ievadi kilogramu daudzumu: ")

        if kilograms.replace('.', "", 1).isdigit():
            kg = float(kilograms)
            lb = kg * KG_TO_LB
            print(f"{kg} kilogrami ir {lb:.2f} mārciņas." )
        else:
            print("lūdzu ievadi veselu skaitli vai daļskaitli, mēģini vēlreiz")
        
    elif izvele2 == "b":
        marcina = input("Ievadi mārciņu daudzumu: ")
        if marcina.replace('.', "", 1).isdigit():
            lb = float(marcina)
            kg = lb / KG_TO_LB
            print(f"{lb} mārciņas ir {kg:.2f} kilogrami.")
        else:
            print("lūdzu ievadi veselu skaitli vai daļskaitli, mēģini vēlreiz")

if izvele == "3":
    izvele2 = input("Izvēlies a) litri uz galoniem vai b) galoni uz litriem: ")

    if izvele2 == "a":
        li = input("Ievadi litru daudzumu: ")

        if li.replace('.', "", 1).isdigit():
            l = float(li)
            g = l * L_TO_GAL
            print(f"{l} litri ir {g:.2f} galoni." )
        else:
            print("lūdzu ievadi veselu skaitli vai daļskaitli, mēģini vēlreiz")
        
    elif izvele2 == "b":
        gal = input("Ievadi galonu daudzumu: ")
        if gal.replace('.', "", 1).isdigit():
            g = float(gal)
            l = g / L_TO_GAL
            print(f"{g} galoni ir {l:.2f} litri.")
        else:
            print("lūdzu ievadi veselu skaitli vai daļskaitli, mēģini vēlreiz")

if izvele == "4":
    izvele2 = input("Izvēlies a) dolāri uz eiro vai b) eiro uz dolāriem: ")

    if izvele2 == "a":
        dol = input("Ievadi dolāru daudzumu: ")

        if dol.replace('.', "", 1).isdigit():
            d = float(dol)
            eur = d * DOL_TO_EUR
            print(f"{d} dolāri ir {eur:.2f} eiro." )
        else:
            print("lūdzu ievadi veselu skaitli vai daļskaitli, mēģini vēlreiz")
        
    elif izvele2 == "b":
        e = input("Ievadi eiro daudzumu: ")
        if e.replace('.', "", 1).isdigit():
            eur = float(e)
            d = eur / DOL_TO_EUR
            print(f"{eur} eiro ir {d:.2f} dolāri.")
        else:
            print("lūdzu ievadi veselu skaitli vai daļskaitli, mēģini vēlreiz")