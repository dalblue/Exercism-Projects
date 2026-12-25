alphabet="abcdefghijklmnopqrstuvwxyz"
numbers="1234567890"

def encode(plain_text):
    encodedtext=""
    counter=1
    for char in plain_text:
        if char!=" " and char not in {",","."}:
            if (counter-1)%5==0 and counter>1:
                encodedtext+=" "
            if char in alphabet:
                encodedtext+=alphabet[(len(alphabet)-alphabet.index(char))-1]
            if char in alphabet.upper():
                encodedtext+=alphabet[(len(alphabet)-alphabet.index(char.lower()))-1]
            if char in numbers:
                encodedtext+=char
            counter+=1
    return encodedtext


def decode(ciphered_text):
    decodedtext=""
    for char in ciphered_text:
        if char!=" ":
            if char in alphabet:
                decodedtext+=alphabet[(len(alphabet)-alphabet.index(char))-1]
            if char in numbers:
                decodedtext+=char
    return decodedtext
