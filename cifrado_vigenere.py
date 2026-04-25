# A B C D E F G H I J K  L  M  N  O  P  Q  R  S  T  U  V  W  X  Y  Z
# 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25
# Palabra = HOLA
# Clave = SOL 
# dic = {"a" : 0, "b" : 1}
# data  = input().lower()
# clave = input().lower()
# n = len(data)
# n1 = len(clave)

#for i in range(0,n,+1):
#    print(data[i])
# for clave in dic:
    # print("Clave", clave, "Valor:", dic[clave])

# for valor in dic.values():
#     print(valor)
# for clave in dic.keys():
#     print(clave)
# for clave,valor in dic.items():
#     print(clave, valor)          

# dic =  { chr(i): i - 97 for i in range(97,123)}

# i =0
# j =0
# new = ""
# while i < n :
#     new=new + clave[j]
#     j+=1
#     i+=1
#     if j == n1:
#         j=0    

# print(new)        
# for i in range(0,len(new),+1):
#     print(chr[i])

# it = 0
# res = 0
# while it < n:
#     for clave,valor in dic.items():
#         if clave == new[it]:
#             res = res + valor
#             print(res)
#     it+=1


def cifrado_vigenere(word : str , key : str) -> str:
    cifrado = ""
    i = 0
    j = 0
    while i < len(word):
        w = ord(word[i].lower()) - 97 
        k = ord(key[j].lower()) - 97 

        c = (w + k) % 26

        cifrado+=chr(c + 97)

        i+=1
        j+=1
        if j == len(key):
            j = 0
    return cifrado

#print(cifrado_vigenere("hola","sol"))

def hexa_ascci(data : str)-> str:
    word = ""
    

"""
"Has llegado al Mainframe. Aquí el cifrado muta: usan Vigenère. La clave no es un número 
fijo, es una palabra entera que altera el desplazamiento letra por letra.

Tu código deberá ser impecable. Escribe un script que rastree tu posición en el 
mensaje y la empareje cíclicamente con la letra correcta de la contraseña corporativa. 
Ajusta tus bucles, burla el protocolo y toma el control de la bóveda."

Answer the questions below
Has llegado a la bóveda de datos central de la Megacorporación. El núcleo está protegido 
por un cifrado Vigenère. El registro de seguridad capturó el código de anulación, pero 
está cifrado. Afortunadamente, nuestra división de inteligencia extrajo la clave maestra 
de un ejecutivo: UTEC. Los símbolos de protocolo ({, }) no están cifrados.

Datos Interceptados: UT3C{PBKGHXVG}
"""



# Dato interceptado = UT3C{PBKGHXVG}
# clave = UTEC


def Decifrado_vigenere(word : str , key : str) -> str:
    decifrado = ""
    i = 0
    j = 0
    while i < len(word):
        if ord(word[i]) == ord(word[i].lower()):
            w = ord(word[i]) - 97 
            k = ord(key[j]) - 97 
            c = (w - k) % 26
            decifrado+=chr(c + 97)
        else:
            w = ord(word[i]) - 65 
            k = ord(key[j]) - 65 
            c = (w - k) % 26
            decifrado+=chr(c + 65)
        i+=1
        j+=1
        if j == len(key):
            j = 0

    return decifrado
# print(Decifrado_vigenere("PBKGHXVG","UTEC"))
# decifrado = VIGENERE 

"""
La bóveda está abierta, pero para extraer los archivos y borrar tus huellas, 
el Mainframe exige una prueba de "Handshake" (apretón de manos). Debes demostrar 
que eres un administrador autorizado cifrando tú mismo la palabra de pase PYTHON 
utilizando la clave corporativa de nivel 1: CIBER.

Datos Originales (A cifrar): PYTHON
Clave Corporativa: CIBER        

"""   

def cifrado_vigenere(word : str , key : str) -> str:
    cifrado = ""
    i = 0
    j = 0
    while i < len(word):
        if ord(word[i]) == ord(word[i].lower()):
            w = ord(word[i]) - 97 
            k = ord(key[j]) - 97 
            c = (w + k) % 26
            cifrado+=chr(c + 97)
        else:
            w = ord(word[i]) - 65 
            k = ord(key[j]) - 65 
            c = (w + k) % 26
            cifrado+=chr(c + 65)
        i+=1
        j+=1
        if j == len(key):
            j = 0

    return cifrado
print(cifrado_vigenere("PYTHON","CIBER"))
 # cifrado = RGULFP 