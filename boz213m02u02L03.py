#Çözüm-1
metin = input("Metin girin: ")
metin = metin.replace(" ", "").lower()

if metin != "" and metin == metin[::-1]:
    print("It's a palindrome")
else:
    print("It's not a palindrome")
    


#Çözüm-2 
metin = input("Metin girin: ")

# Bosluklari siliyoruz ve tum harfleri kucuk harf yapiyoruz
temiz = metin.replace(" ", "").lower()

# Metni tersten yazdiriyoruz
ters = temiz[::-1]

# Bos degilse ve tersi kendisine esitse palindromdur
if temiz != "" and temiz == ters:
    print("It's a palindrome")
else:
    print("It's not a palindrome")
