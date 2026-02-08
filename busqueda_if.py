# Proveer el termino buscado
# Output: primer renglon: Autora, Obra, Precio, Unidades
import resultados_busqueda

def busqueda():
    search = True
    # csv con proveedores para ofrecer las opciones que se anyaden a un array
    proveedores = []
    with open('proveedores.txt') as file:
        for line in file:
            line = line.replace('\n', '')
            proveedores.append(line)
    
    print("\t  Iniciando busqueda, para cancelarla escribe 0 + ENTER\n")
    while search:
        # Since there is only one list, there is no need from this line until usa solo caracteres a-z

        print("\t  No: Registro")
        for i, proveedor in enumerate(proveedores):
            print(f"\t  {i+1}: {proveedores[i]}")
        print()
        index = input("\t  Escribe el numero (No) del registro que deseas revisar: ")
        if index == '0':
            break
        index = int(index) - 1
        print("\n\t  Usa solo caracteres a-z")

        pattern = input("\t  Que palabra buscas? ")
        if pattern == '0':
            break
        # Check if this function still works
        resultados = resultados_busqueda.match_list(proveedores[index], pattern)
        if len(resultados) == 0:
            print("\t No hay ninguna coincidencia")
        else:
            for resultado in resultados:
                print(resultado)

        print("\tBusqueda terminada. Iniciando una nueva busqueda\n")

    
