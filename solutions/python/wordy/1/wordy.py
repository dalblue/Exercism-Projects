def answer(question):
    numberset={"1","2","3","4","5","6","7","8","9","0","-"}
    operatorlist=["plus","minus","multiplied","divided"]
    wordlist=question.split(" ")
    totalnum=""
    operator=""
    operand=""

    if any(character in ["cubed?", "squared?"] for character in wordlist):
        raise ValueError("unknown operation")
    if not any(character in numberset for character in wordlist[-1]):
        raise ValueError("syntax error")
    numbercount=0
    operatorcount=0
    for char in wordlist:
        if any(character in numberset for character in char):
            numbercount+=1
        if char in operatorlist:
            operatorcount+=1
        if operatorcount==1 and numbercount==0:
            raise ValueError("syntax error")
    if operatorcount!=numbercount-1:
        raise ValueError("syntax error")
    
    if len(wordlist)==3:
        totalnum=int(wordlist[-1][0:-1:])
    
    if len(wordlist)>3:
        for char in wordlist:
            if any(character in numberset for character in char):
                if char!=wordlist[-1]:
                    if not totalnum:
                        totalnum=int(char)
                    if totalnum:
                        operand=int(char)
                if char==wordlist[-1]:
                    operand=int(wordlist[-1][0:-1:])
                if operator==operatorlist[0]:
                    totalnum+=operand
                if operator==operatorlist[1]:
                    totalnum-=operand
                if operator==operatorlist[2]:
                    totalnum*=operand
                if operator==operatorlist[3]:
                    totalnum/=operand
            if char in operatorlist:
                operator=char
    return totalnum

print(answer("What is 1 plus 1 plus 1?"))