def suma_mayores_o_iguales(valor, lista):

    if not lista:
        return 0
    
    primer_elemento = lista[0]
    resto_de_lista = lista[1:]
    
    #RECURSIVIDAD
    if primer_elemento >= valor:
        return primer_elemento + suma_mayores_o_iguales(valor, resto_de_lista)
    else:
        return suma_mayores_o_iguales(valor, resto_de_lista)

mi_lista = [2, 7, 3, 5, 10, 1]
valor_limite = 5

resultado = suma_mayores_o_iguales(valor_limite, mi_lista)

print(f"La suma de los números mayores o iguales a {valor_limite} es: {resultado}")
# suma = 22