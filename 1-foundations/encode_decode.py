# Design an algorithm to encode a list of strings to a string. The encoded string is then sent over the network and is decoded back to the original list of strings.

# No encryption whatsoever
# just a way to send a string overall in a network is to concatenate it using a known separator, decode using a split.

def encode(strs : list[str]) -> str:
    return "_".join(strs)

def decode(digest: str) -> str :
    return digest.split("_") 


example = ["Hello","World","!","I","'","m","here"]

print(encode(example))
print(decode(encode(example)))