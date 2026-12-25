Alphabet="abcdefghijklmnopqrstuvwxyz"
Numbers="1234567890"

def encode(plain_text):
    encodedtext=""
    counter=1
    for char in plain_text:
        if char!=" " and char not in {",","."}:
            if (counter-1)%5==0 and counter>1:
                encodedtext+=" "
            if char in Alphabet:
                encodedtext+=Alphabet[(len(Alphabet)-Alphabet.index(char))-1]
            if char in Alphabet.upper():
                encodedtext+=Alphabet[(len(Alphabet)-Alphabet.index(char.lower()))-1]
            if char in Numbers:
                encodedtext+=char
            counter+=1
    return encodedtext


def decode(ciphered_text):
    decodedtext=""
    for char in ciphered_text:
        if char!=" ":
            if char in Alphabet:
                decodedtext+=Alphabet[(len(Alphabet)-Alphabet.index(char))-1]
            if char in Numbers:
                decodedtext+=char
    return decodedtext
