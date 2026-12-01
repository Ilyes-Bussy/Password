import hashlib
import json
password = input("Choisissez un mot de passe sécurisé : ")

carractere = [".", ",", ";", ":", "!", "?", "…", "¡", "¿", "'", "\"", "«", "»", "“", "”", "‘", "’", "‹", "›", "-", "–", "—", "_", "/", "\\", "|", "¦", "(", ")", "[", "]", "{", "}", "<", ">", "@", "#", "&", "*", "~", "^", "°", "•", "·", "©", "®", "™", "§", "¶", "†", "‡", "€", "$", "£", "¥", "¢", "¤", "₿", "₹", "₽", "₩", "+", "-", "×", "÷", "=", "≠", "≈", "±", "%", "‰", "<", ">", "≤", "≥", "∞", "√", "∑", "∏", "∆", "π", "µ", "Ω", "²", "³", "¹", "½", "¼", "¾", "À", "Â", "Ä", "É", "È", "Ê", "Ë", "Î", "Ï", "Ô", "Ö", "Ù", "Û", "Ü", "Ÿ", "Ç", "æ", "Æ", "œ", "Œ", "ß", "ñ", "Ñ", "ø", "Ø", "å", "Å"]

lettre = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

minuscule = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

chiffre = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

n = 8

with open("password.json") as f:
    data = json.load(f)


while  (len(set(password).intersection(lettre)) == 0 or len(set(password).intersection(minuscule)) == 0 or len(set(password).intersection(chiffre)) == 0 or len(password) < n or len(set(password).intersection(carractere)) == 0  ):
    if len(set(password).intersection(lettre)) == 0:
        print('Ne contient pas de Majuscule')
        password = input('Créez un autre mot de passe: ')
    elif len(password) < n:
        print('Nombre minimum de caractères:', n)
        password = input('Créez un autre mot de passe: ')
    elif len(set(password).intersection(carractere)) == 0:
        print('Ne contient pas de caractère spécial')
        password = input('Créez un autre mot de passe: ')
    elif len(set(password).intersection(minuscule)) == 0:
        print('Ne contient pas de Minuscule')
        password = input('Créez un autre mot de passe: ')
    elif len(set(password).intersection(chiffre)) == 0:
        print('Ne contient pas de chiffre')
        password = input('Créez un autre mot de passe: ')

print("Mot de Passe valide")


hash_password = hashlib.sha256(password.encode()).hexdigest()
print(hash_password)



user = input("Votre nom d'utilisateur : ")
data[user] = hash_password

while hash_password in data.values():
    if hash_password in data.values():
        print("Mot de passe déjà utilisé")
        password = input("Saisisez un nouveau mdp : ")


with open("password.json", "w") as f:
    json.dump(data, f)



