"""
"El ICE de este sector utiliza seguridad heredada: Cifrado César. Las letras han sido empujadas 
matemáticamente a través del alfabeto.

Escribe un script para restar ese desplazamiento y revertir el flujo. Si no conoces la 
clave, no intentes adivinar; programa un bucle que pruebe las 26 combinaciones posibles 
en milisegundos hasta que la firma del sistema quede expuesta. Rómpelo"

Answer the questions below
Hemos interceptado las comunicaciones de una pandilla de mercenarios contratados por 
la Megacorporación. Usan radios de baja frecuencia con un cifrado de desplazamiento 
arcaico. Nuestro escáner indica que todas las letras han sido empujadas hacia adelante 
exactamente 5 posiciones en el alfabeto. Los números y símbolos del protocolo (3, {, }, _) 
quedaron intactos.

Datos Interceptados: ZY3H{hjxfw_gfxnht}
"""
def decifrado_Cesar(word : str , key : int) -> str:
    decifrado = ""
    i = 0
    while i < len(word):
        if word[i] == word[i].lower():
            w = ord(word[i]) - 97
            c = (w + key) % 26
            decifrado+=chr(c + 97)

        else :
            w = ord(word[i]) - 65
            c = (w + key) % 26
            decifrado+=chr(c + 65)
    
        i+=1
    return decifrado
print(decifrado_Cesar("jfilywlymljav",19))
#print(decifrado_Cesar("ZYHhjxfwgfxnht",5))
# Dato interceptado = ZY3H{hjxfw_gfxnht}
#decifrado = UTCcesarbasico
# final = UT3C{cesar_basico}

"""
Has llegado a un nodo de alta seguridad (ICE) que protege el servidor central. 
El paquete de datos está cifrado con el mismo método arcaico, pero esta vez el
 sistema cambia la clave de rotación dinámicamente y no sabemos cuál es. Sin embargo, 
 tu cyberdeck sabe que todos los paquetes válidos de esta red comienzan con la cabecera 
 estándar "UT3C{"

Datos Interceptados: BA3J{jfily_wlymljav}
"""

def Num_posion_Cesar(word : str , key : str) -> int:
    res = 0
    i = 0
    num = 0
    while i < len(word):
        if word[i] == word[i].lower():
            w = ord(word[i]) - 97
            num = ord(key[i]) - 97
            res = num - w
                
        else :
            w = ord(word[i]) - 65
            num = ord(key[i]) - 65
            res = num - w
    
        i+=1
    return res 
#print(Num_posion_Cesar("B","D"))
# UT3C{cyber_perfecto