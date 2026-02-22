print("----Atbilstības pārbaudītājs")

try:
    vecuma_ievade = input("Ievadiet savu vecumu: ")
    vecums = int(vecuma_ievade)

    if vecums < 0:
        print("Kļūda: Vecums nevar būt negatīvs skaitlis!")
    elif vecums > 125:
        print("Kļūda: Lūdzu, ievadiet reālu vecumu (līdz 125).")#vecuma ierobežojumi
    else:
        aplieciba = input("Vai Jums ir autovadītāja apliecība? jā/nē:  ").lower()
        veterans = input("Vai Jūs esiet veterāns? jā/nē:  ").lower()
        students = input("Vai Jūs esiet students? jā/nē:  ").lower()

        vb = vecums >= 18 # drīkst balsot no 18 gadiem
        vi = vecums >=21 and aplieciba == "jā" #atbilst auto īrei
        sa = vecums >= 65 or veterans == "jā" # atbilst senioru atlaidei
        st = (16<= vecums <=26) and students == "jā" #atbilst studenta atlaidei

        print(f"""
------
Balsošana:       {"Jā" if vb else "Nē"}
Auto Īre:        {"Jā" if vi else "Nē"}
Senioru atlaide: {"Jā" if sa else "Nē"}
Studentu atlaide:{"Jā" if st else "Nē"}""")

except ValueError:
    print(f"Kļūda: '{vecuma_ievade}' nav derīgs skaitlis! Lūdzu, ievadiet vecumu cipariem.") #ja vecums neatbilst kritērijiem