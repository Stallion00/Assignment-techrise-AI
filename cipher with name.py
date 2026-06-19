name = 'CHUKWUEMEKA NWOKOCHA'
#name split to get the first name
name.split()
first_name = name.split()[0]
shift = len(first_name) #get the number of letters in the first name
encrypted = ""
for x in name:
    if x.isalpha():
        letter = x.upper()
        position = ord(letter) - ord('A') #to get the unicode value of the letters and make it match with the alphabets
        encrypt = position + shift #to encrpyt the name by shifting it forward by the number of letters in the first name
        encrypt %= 26 #to wrap around the end of the alphabet z
        new_letter = chr(encrypt + ord('A')) #converts the enrypted unicode back to letters
        encrypted += new_letter #adds the encrypted letters to the emtpty string 
    else:
        encrypted += x #adds the space in the name
print("Encrypted name:", encrypted)

decrypted = ""
for x in encrypted:
    if x.isalpha():
        letter = x.upper()
        position = ord(letter) - ord('A')
        decrypt = position - shift #decrypts the ecryption
        decrypt %= 26
        new_letter = chr(decrypt + ord('A'))
        decrypted += new_letter
    else:
        decrypted += x
print("Decrypted name:", decrypted)
