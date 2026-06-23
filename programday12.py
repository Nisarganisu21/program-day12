#program to sort dictionary by keys
d={"banana":3,"apple":1,"cherry":2}
sorted_dict=dict(sorted(d.items()))
print("sorted dictionary by keys:")
print(sorted_dict)

#sort dictionary by values
d={"banana":3,"apple":1,"cherry":2}
sorted_dict=dict(sorted(d.items(),key=lambda item :item[1]))
print("sorted dictionary by values:")
print(sorted_dict)

#to count frequency of charecter
s="nisarga aaa"
freq={}
for ch in s:
    freq[ch]=freq.get(ch,0)+1
print("character frequency:")
print(freq)

#to find key with maximum value
d={"a":10,"b":25,"c":15}
max_key=max(d,key=d.get)
print("key with maximum value :",max_key)

#to convert two listes into a dict
keys =["id","name","age"]
values=[1,"nisarga",21]
d=dict(zip(keys,values))
print("dictionary:",d) #zip() to pair elsments --- convert zip object to dictionary
