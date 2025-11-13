#Unicode A-Z: 65-90  a-z: 97-122
def castar(original,shift):
    output = []
    final = []
    list(original)
    for uni in original:
        uni = ord(uni)
        if uni >= 97 and uni <= 122:
            uni += shift
            if uni > 122:  # for the num over range of number
                uni = 96 + (uni - 122)
            output.append (uni)
        elif uni >= 65 and uni <= 90:
            uni += shift
            if uni > 90:   # for the num over range of number
                uni = 64 + (uni - 90)
            output.append (uni)
        else:
            output.append (uni)
    for i in output:
        final.append(chr(i))
    print(''.join(final))
original = input("Original words: ")
shift = int(input("Shift: "))
castar(original,shift)

