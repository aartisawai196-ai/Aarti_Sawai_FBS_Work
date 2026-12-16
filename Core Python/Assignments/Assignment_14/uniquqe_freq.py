# write a python programto find all the unique words and count the frequency of occurrences
# from a given list of strings use python set data type

data=["apple","mango","apple","mango","banana","chicku"]
print('Unique Fruits',set(data))

for w in data:
    print(w,data.count(w))


