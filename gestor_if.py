print("\n\tBIENVENIDA/X AL GESTOR DE LA LIBRERIA 'NUESTRA AMÉRICA'")

current_customers = []
# complete menu
drinks = [['Americano', 33.0], ['Espresso', 33.0], ['Cappuccino', 38.0]]
snacks = [['Concha', 40.0], ['Brownie', 35.0]]
extras = [['L_deslactosada', 3.0], ['L_vegetal', 5.0], ['Espresso', 5.0], ['Grande', 5.0]]

def new_customer(customers: list, new_customer: str):
    new_list = []
    new_list.append(new_customer)
    new_customer = new_list
    customers.append(new_customer)

def show_content(arr: list):
    print(f"\n\t\tNúmero")
    for i, cont in enumerate(arr):
        print(f"\t\t{i+1:<10} {arr[i][0]:<20}")
    num = int(input('\n\t\tElige un número: '))
#There is a bug when 0 is pressed
    if num < 1 or num > len(arr):
        return print(f"\n\t\tOJO: Elegiste {num}, no es un numero en la lista")
    index = arr[num-1]
    print(f"\n\t\tElegiste {index[0]}")
    return index

while True:
    print("\n\tGESTOR")
    print("\n\t0. Cerrar gestor; 1. Ver menú; 2. Crear carrito; 3. Ver comandas; 4. Agregar articulo al menu; \n")
    accion = input("\t¿Qué deseas hacer? ")
    print()
    if accion == '0':
        print('\n\tCerrando el gestor.')
        # Add a warning? 'You are leaving this interface. Are you sure?' / check the length of current_customers
        break

    elif accion == '1':       
        while True:     
            print("\n\t\tMENÚ")
            if len(current_customers) == 0:
                print('\t\tAún no hay registro de clientes')
                name = input('\t\tEscibe el nombre de la nueva/el nuevo cliente: ')
                new_customer(current_customers, name)
            customer = show_content(current_customers)      
            print('\n\t\t0. Cerrar menú; 1. Bebidas; 2. Bocadillos \n')
            eleccion = input('\t\tElige: ')
            if eleccion == '0':
                print("\n\t\tSe termina la vista del menú. Volviendo a la página principal")
                break
            elif eleccion == '1':
                drink = []
                choice = show_content(drinks)
                drink.append(choice[0])
                drink.append(choice[1])
                print()
                for i, extra in enumerate(extras):
                    print(f"\t\t{i+1:<10} {extra[0]:<15} ${extra[1]:.2f}")
                # if ext_num == '0', no extra added; else extras[i] is appended to drink
                ext_num = input("\n\t\tEscribe el número o números separados por un espacio. No agregar extras (0): ")
                numbers = ext_num.split()
                for num in numbers:
                    if num == '0':
                        break
                    num = int(num) - 1
                    drink[0] += '|' + extras[num][0][:3] 
                    drink[1] += extras[num][1]
                customer.append(drink) 
            
            elif eleccion == '2':
                # menu_fn
                snack = show_content(snacks)
                customer.append(snack)

    elif accion == '2':
        # add a new customer in current_customers array
        print('\n\t\t¡¡¡Registra una nueva/un nuevo cliente!!!\n')
        name = input('\t\tAnota su nombre: ')
        new_customer(current_customers, name)  
        
    elif accion == '3':
        # show orders in current_customers
        print("\n\t\tVER COMANDAS")
        if len(current_customers) == 0:
            print("\n\t==> OJO: Aún no has agregado clientxs a la comanda.\n")
            continue
        else:
            comanda = show_content(current_customers)
            print(f"\n\t\tComanda de {comanda[0]}\n")
            acc = 0
            for i, item in enumerate(comanda):
                if i == 0:
                    continue
                print(f"\t\t{comanda[i][0]:<25} ${comanda[i][1]:.2f}")
                acc += comanda[i][1]
            print(f"\t\tTotal:\t\t\t  ${acc:.2f}\n")

    elif accion == '4':
        print("\n\tAgregar o eliminar un articulo del menu")
        print("\n\t0. Cancelar, 1. Agregar o 2. Eliminar un articulo:\n")
        eleccion = input("\tElige: ")

        if eleccion == '0':
            print("\n\tCerrando 'Agregar articulo'")
            continue
        elif eleccion == '1':
            print("\n\tDeseas agregar 1. una bebida o 2. un bocadillo, cualquier otro numero para salir")
            new_item = input("\n\tElige: ")
            if new_item == '1':
                new_drink = []
                drink = input("\n\tAnota el nombre de la bebida: ")
                price = float(input("\n\tAnota su precio: "))
                new_drink.append(drink)
                new_drink.append(price)
                drinks.append(new_drink)
            elif new_item == '2':
                # agregar nombre y precio
                new_snack = []
                snack = input("\n\tAnota el nombre del bocadillo: ")
                price = float(input("\n\tAnota su precio: "))
                new_snack.append(snack)
                new_snack.append(price)
                snacks.append(new_snack)
            else:
                print(f"==> OJO: Escribiste {new_item}\nDebes elegir entre 1 bebida o 2 bocadillo")
        elif eleccion == '2':
            print("\n\tDeseas eliminar 1. una bebida o 2. un bocadillo")
            delendum = input("\n\tElige: ")
            if delendum == '1': 
                for i, drink in enumerate(drinks):
                    print(f"\t\t{i:<10} {drink[0]:<20} ${drink[1]:.2f}")
                deleted_drink = int(input("\n\tElige el numero de la bebida que se eliminara: "))
                if len(drinks) - 1 >= deleted_drink:
                    print(f"\n\tEliminaste {drinks[deleted_drink][0]}")
                    del drinks[deleted_drink]
                else:
                    print(f"\tERROR: {deleted_drink} no esta en la lista")
            elif delendum == '2': 
                for i, snack in enumerate(snacks):
                    print(f"\t\t{i:<10} {snack[0]:<20} ${snack[1]:.2f}")
                deleted_snack = int(input("\n\tElige el numero del bocadillo que se eliminara: "))
                if len(snacks) - 1 >= deleted_snack:
                    print(f"\n\tEliminaste {snacks[deleted_snack][0]}")
                    del snacks[deleted_snack]
                else:
                    print(f"\tERROR: {deleted_snack} no esta en la lista")
            else:
                print(f"==> OJO: Escribiste {delendum}\nDebes elegir entre 1 bebida o 2 bocadillo")

print("\n\t¡HASTA PRONTO!\n")
