def rebase(input_base, digits, output_base):
    if input_base<2:
        raise ValueError("input base must be >= 2")
    if output_base<2:
        raise ValueError("output base must be >= 2")
    for num in digits:
        if num<0 or num>=input_base:
            raise ValueError("all digits must satisfy 0 <= d < input base")
    
    def tobase10(input_base, digits):
        converteddigits=[]
        dig=len(digits)-1
        convertedtotal=0
        for char in digits:
            convertedtotal+=char*(input_base**dig)
            dig-=1
        for char in str(convertedtotal):
            converteddigits.append(int(char))
        return converteddigits

    def frombase10(digits, output_base):
        converteddigits=[]
        preconverteddigits=int("".join(map(str, digits)))
        while preconverteddigits>=1:
            converteddigits.insert(0, preconverteddigits%output_base)
            preconverteddigits=preconverteddigits//output_base
        return converteddigits
    
    if all(char==0 for char in digits):
        return [0]
    
    else:
        if output_base==10:
            return tobase10(input_base, digits)
        if input_base==10:
            return frombase10(digits, output_base)
        if output_base!=10 and input_base!=10:
            return frombase10(tobase10(input_base, digits), output_base)