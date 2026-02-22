import random

def spele():
    while True: # Ārējais cikls, lai piedāvātu spēlēt vēlreiz
        print("--- Esmu iedomājies skaitli no 1 līdz 100 ---")
        print("Tev ir 10 mēģinājumi, lai to uzminētu.")
        
        idomatais_skaitlis = random.randint(1, 100)
        meginajumu_skaits = 0
        uzminets = False
        MAX_MEGINAJUMI = 10

        while meginajumu_skaits < MAX_MEGINAJUMI:
            ievade = input(f"{meginajumu_skaits + 1}. mēģinājums. Tavs minējums: ")

            #Apstrādājam nekorektu ievadi (nav skaitlis)
            try:
                minejums = int(ievade)
            except ValueError:
                print("Kļūda: Lūdzu, ievadi veselu skaitli!")
                continue 
            meginajumu_skaits += 1
            
            if minejums < idomatais_skaitlis:
                print("Par mazu!")
            elif minejums > idomatais_skaitlis:
                print("Par lielu!")
            else:                   # pārtraucam iekšējo ciklu
                uzminets = True
                break 

         #Spēles beigu paziņojums
        if uzminets:
            print(f"Apsveicu! Tu uzminēji skaitli {idomatais_skaitlis} ar {meginajumu_skaits}. mēģinājumu!")
        else:
            print(f"Žēl, mēģinājumi beidzās. Mans iedomātais skaitlis bija {idomatais_skaitlis}.")

        #Piedāvājums spēlēt vēlreiz
        velreiz = input("Vai vēlies spēlēt vēlreiz? (j/n): ").lower()
        if velreiz != 'j':
            print("Paldies par spēli!")
            break 

if __name__ == "__main__":
    spele()