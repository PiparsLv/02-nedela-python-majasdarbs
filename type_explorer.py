print("---------------------")
print("-----Piešķirt vismaz 2 pamata tipu vērtības mainīgajiem(str, int, float, bool, None)----")
#str ir string jeb teksts, ko varam pievienot mainīgajiem un vienmēr tas tiek likts pēdiņās
Vards = "Edgars"
Uzvards = "Cepels"
iesauka = str("Cālis") #pievienojot str tipu mēs klasificējam to kā tikai tekstu

print(("Vārds uzvārds un iesauka personai ir"), Vards, Uzvards, iesauka)
print(type(Vards))

#int ir savukārt vesels skaitlis, ja norādīsim skaitli ar komatu vai tekstu python skaitli aiz komata neatpazīs un pieņems tikai veselo skaitli kā vienību, nenoapaļojot
garums = int(2)
svars = int(100) 
#svars = int(100.7)

print("Minētās personas augums ir", garums,"m", "savukārt svars", svars,"kg" )
print(type(garums))



platums = float(155.5)  #izmantojot float mēs varam klasificēt mainīgo kā daļskaitli, ko python atpazīs un izvadīs norādīto skaitli atšķirība no int
augstums = float(55.7)

print("galda platums ir", platums, "un augstums ir", augstums)
print(type(platums))


diena = True   #izmantojot bool mēs noteiksim vērtības true false principu, atbilst/neatbilst
nakts = False

print("kad spīd saule ir nakts", nakts)
print("Kad spīd saule ir diena", diena)
print(type(nakts))



K = None       #None ir datu tips kas norāda uz tukšumu
print(K)
print(type(K))
print(K == False)
z = K

print("------Konsoles izvade ar katras vērtības tipu------")
print(type(Vards), type(garums), type(platums), type(diena), type(K))

print("-----Truthy/Falsy uzvedības piemēri-------")

print(bool(diena))  #True - izsaukts mainīgais diena, kas jau ir mainīgais ar nopzīmi true
print(bool(K))      #False - izsaukts mainīgais K, kas ir ar nozīmi None, kā rezultātā nav vērtības un izvada False
print(bool(platums)) #True - izsaukts mainīgais kas ir float un skaitlis
print(bool(platums == diena)) #false - tiek izsaukts salīdzinājums kas neatbilst
print(bool(type(platums) == type(augstums))) #true - tiek salīdzināti vienādi tipi, kas izvada true

print("-------Tiešās datu pārveides------")

print(garums + 5) # 7 mainīgajam garums ir jau iedota vērtība
#print("garums"+ 5) #errors jo garums tiek formatēts kā teksts
print(int("2")+ 5) #uzdots uzdevums lasīt tekstu 2 kā integer vesels skaitlis
#print(int("2.5")+ 5) #errors jo nekorekti norādīts  kā lasīt tekstu
print(float("2.5")+ 5) #python var identificēt un formatēt tekstu par float, jo daļskaitlis
