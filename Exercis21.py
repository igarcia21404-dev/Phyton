def es_palindrom(palabra):
    palabra = palabra.lower()
    return palabra == palabra[::-1]

print(es_palindrom("radar"))
print(es_palindrom("ara"))
print(es_palindrom("civic"))
print(es_palindrom("rallar"))
print(es_palindrom("tapat"))
print(es_palindrom("simis"))
print(es_palindrom("refer"))