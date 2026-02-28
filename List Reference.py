lista=[4,5,6,7,8,8]
listb=lista.append(lista)
listc=listb
print(id(listc) == id(listb))
print(id(lista))
print(id(listb))
print(id(listc))
