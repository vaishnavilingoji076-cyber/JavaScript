v="vaishnav"

freq={}

for ch in v:
    if ch in freq:
        freq[ch]+=1
    else:
        freq[ch]=1

print(freq)