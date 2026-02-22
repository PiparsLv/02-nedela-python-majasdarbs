print("---------------------")
print("-----Piešķirt vismaz 2 pamata tipu vērtības mainīgajiem(str, int, float, bool, None)----")
#str ir string jeb teksts, ko varam pievienot mainīgajiem un vienmēr tas tiek likts pēdiņās
Vards = "Edgars"
Uzvards = "Cepels"
iesauka = str("Cālis") #pievienojot str tipu mēs klasificējam to kā tikai tekstu

print(("Vārds uzvārds un iesauka personai ir"), Vards, Uzvards, iesauka)

#int ir savukārt vesels skaitlis, ja norādīsim skaitli ar komatu vai tekstu python skaitli aiz komata neatpazīs un pieņems tikai veselo skaitli kā vienību, nenoapaļojot
garums = int(2)
svars = int(100) 
#svars = int(100.7)

print("Minētās personas augums ir", garums,"m", "savukārt svars", svars,"kg" )

#izmantojot float mēs varam klasificēt mainīgo kā daļskaitli, ko python atpazīs un izvadīs norādīto skaitli atšķirība no int

platums = float(155.5)
augstums = float(55.7)

print("galda platums ir", platums, "un augstums ir", augstums)

#izmantojot bool mēs noteiksim vērtības true false principu, atbilst/neatbilst

diena = True
nakts = False

print("kad spīd saule ir nakts", nakts)
print("Kad spīd saule ir diena", diena)

#None norāda uz tukšumu

K = None
#var pielietot salīdzīnāšanas principu

