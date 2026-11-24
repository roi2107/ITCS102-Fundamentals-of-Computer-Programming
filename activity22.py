#list and dictionary

#level 1
asta = ["flaw of the world"]
black_clover = ["asta", "yuno", "noelle", "yami", "yami"]
attack_on_titan  = ["eren", "armin", "mikasa",]
seven_deadly_sins = ["meliodas", "ban", "diane", "king", "gowther", "merlin", "escanor"]

#level 2
asta = ["Wizard King", "Flaw of the world", "Anti Magic"]
yuno = ["Prince of spade kingdom", "Prodigy", "Wind Magic"]
noelle = ["Royalty", "Black blull member", "Water Magic"]
yami = ["Black bull captain", "Muscular", "Dark Magic"]

eren = ["Independent", "Brown hair", "Attack titan", "Founding titan"]
armin = ["Smart", "Yellow hair", "Coward", "Collosal titan"]
mikasa = ["Strong", "black hair", "Human"]

meliodas = ["Captain", "Yellow hair", " Dragon's Sin of Wrath", "Son of demon king"]
ban = ["Undead", "White hair", "Fox's of Greed"]
diane = ["Giant", "Brown Hair", "Serpent's Sin of Envy"]
king = ["small", "Pillow", "Grizzly's Sin of Sloth"]
gowther = ["Puppet", "Pink hair", " Goat's Sin of Lust"]
merlin = ["Witch", "Black hair", "Boar's Sin of Gluttony "]
escanor = ["Bar tender", "Mustache", "Lion's Sin of Pride"]

#level 3
black_clover = {"Asta": asta , "Yuno": yuno, "Noelle": noelle, "Yami": yami}
attack_on_titan = {"Eren": eren, "Armin": armin, "Mikasa": mikasa}
seven_deadly_sins = {"Meliodas": meliodas, "Ban": ban, "Diane": diane, "King": king, "Gowther": gowther, "Merlin": merlin, "Escanor": escanor}

#genre
fantasy_and_action_adventure = {"Black clover": black_clover, "Seven Deadly Sins": seven_deadly_sins}
dark_fantasy = {"Attack on titan": attack_on_titan}

#main directory
anime = {"New Anime": fantasy_and_action_adventure, "Old anime": dark_fantasy}

print("=== 1. Going down one level ata a time") 
print(anime["Old anime"]["Attack on titan"]["Eren"][1])

print()
print("=== 2. Loop level 1: categories ===")
for catergory in anime:
    print(catergory)

print()
print("=== 3. Loop levels 1-2: categories and titles ===")
for catergory, titles in anime.items():
    print(catergory)
    for title in titles:
        print(" -", title)

print()
print("=== 4. Loop All levels ===")
for catergory, titles in anime.items():
    print(catergory)
    for title, characters in titles.items():
        print(" " + title)
        for name, info in characters.items():
            print("    ", + name)
            print("       Description:", info[0])
            print("       Power:", info[1])

print()
print("=== 5. Count every character ===")
count = 0
for titles in anime.values():
    for characters in titles.values():
        for name in characters:
            count = count + 1
print("Total characters:", count)

print()
print("=== 6. Search for a character ===")
search = "Asta"
found = False
for catergory, titles in anime.items():
    for titles, characters in titles.items():
        if search in characters:
            print(search, "is from", title, "(" + catergory + ")")
            print("Power":, characters[search][1])
            found = True
if found == False:
    print(search, "not found.")
