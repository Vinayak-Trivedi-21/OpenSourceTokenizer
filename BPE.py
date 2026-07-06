import string

stringg = str(input("Enter a string: "))

available_symbols = iter(string.ascii_uppercase)
bpe_lookup = {}
while True:
    pairs = {}
    for i in range(len(stringg) - 1):
        pair = stringg[i : i + 2]
        if pair in pairs:
            pairs[pair] += 1
        else:
            pairs[pair] = 1

    highest_pair = max(pairs, key=lambda x: pairs[x])
    highest_freq = pairs[highest_pair]
    if highest_freq < 2:
        break
    else:
        if highest_pair not in bpe_lookup:
            bpe_lookup[highest_pair] = next(available_symbols)
        stringg = stringg.replace(highest_pair, bpe_lookup[highest_pair])
print(stringg)
