# Array and Hashing


# Design an algorithm to encode a list of strings to a string. The encoded string is then sent over the network and is decoded back to the original list of strings.

# No encryption whatsoever
# just a way to send a string overall in a network is to concatenate it using a known separator, decode using a split.

def encode(strs : list[str]) -> str:
    return "_".join(strs)

def decode(digest: str) -> list[str] :
    return digest.split("_") 


example = ["Hello","World","!","I","'","m","here"]

print(encode(example))
print(decode(encode(example)))


## more advanced technique : length#msg

def encode(strs : list[str]) -> str:
    res =[]
    for s in strs :
        res.append(str(len(s)))
        res.append("#")
        res.append(s)
    return "".join(res)

def decode(s: str) -> list[str]:
    res = []
    i = 0
    while i< len(s):
        j=i
        while s[j] !='#':
            j+=1
        length = int(s[i:j])
        i = j+1
        j = i+length
        res.append(s[i:j])
        i=j
    return res

