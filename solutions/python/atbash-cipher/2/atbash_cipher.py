alphabetlist="abcdefghijklmnopqrstuvwxyz"
numberslist="1234567890"

def encode(plain_text):
    encodedtext=""
    counter=1
    for char in plain_text:
        if char!=" " and char not in {",","."}:
            if (counter-1)%5==0 and counter>1:
                encodedtext+=" "
            if char in alphabetlist:
                encodedtext+=alphabetlist[(len(alphabetlist)-alphabetlist.index(char))-1]
            if char in alphabetlist.upper():
                encodedtext+=alphabetlist[(len(alphabetlist)-alphabetlist.index(char.lower()))-1]
            if char in numberslist:
                encodedtext+=char
            counter+=1
    return encodedtext


def decode(ciphered_text):
    decodedtext=""
    for char in ciphered_text:
        if char!=" ":
            if char in alphabetlist:
                decodedtext+=alphabetlist[(len(alphabetlist)-alphabetlist.index(char))-1]
            if char in numberslist:
                decodedtext+=char
    return decodedtext
