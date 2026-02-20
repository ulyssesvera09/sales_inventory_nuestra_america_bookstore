print("\n\tBIENVENIDA/X AL GESTOR DE LA LIBRERIA 'NUESTRA AMÉRICA'")

current_customers = []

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
    index = arr[num-1]
    print(f"\n\t\tElegiste {index[0]}")
    return index

while True:
    print("\n\tGESTOR")
    print("\n\t0. Cerrar el gestor; 1. Menú; 2. Crear carrito; 3. Ver comandas; \n")
    accion = input("\t¿Qué deseas hacer? ")
    print()
    if accion == '0':
        print('\n\tCerrando el gestor.')
        # Add a warning? 'You are leaving this interface. Are you sure?' / check the length of current_customers
        break

    elif accion == '1':
        # complete menu
        drinks = [['Americano', 38.0, 33.0], ['Espresso', 33.0], ['Cappuccino', 43.0, 38.0]]
        snacks = [['Concha', 40.0], ['Brownie', 35.0]]
        extras = [['L_deslactosada', 3.0], ['L_vegetal', 5.0], ['Espresso', 5.0]]
        
        while True:
            print("\n\t\tMENÚ")
            if len(current_customers) == 0:
                print('\t\tAún no hay registro de clientes')
                name = input('\t\tEscibe el nombre de la nueva/el nuevo cliente: ')
                new_customer(current_customers, name)
                  
            print('\n\t\t0. Cerrar menú; 1. Bebidas; 2. Snacks \n')
            eleccion = input('\t\tElige: ')
            # close
            if eleccion == '0':
                # any message???
                print("\n\t\tSe termina la vista del menú. Volviendo a la página principal")
                break
            # drink
            elif eleccion == '1':
                drink = []
                choice = show_content(drinks)
                drink.append(choice[0])
                # big or small drink and optionally add an extra or serveral extras
                if len(choice) > 2:
                    size = int(input("\n\t\tGrande(1) o pequeño(2)? "))    
                else:
                    size = 1
                drink.append(choice[size])
                print()
                for i, extra in enumerate(extras):
                    print(f"\t\t{i+1:<10} {extra[0]:<15}")
                # if ext_num == '0', no extra added; else extras[i] is appended to drink
                ext_num = input("\n\t\tEscribe el número o números separados por un espacio. No agregar extras (0): ")
                numbers = ext_num.split()
                for num in numbers:
                    if num == '0':
                        break
                    num = int(num) - 1
                    drink[0] += '|' + extras[num][0][:3] 
                    drink[1] += extras[num][1]
                customer = show_content(current_customers)
                customer.append(drink) 
            
            elif eleccion == '2':
                # menu_fn
                snack = show_content(snacks)
                customer = show_content(current_customers)
                customer.append(snack)

    elif accion == '2':
        # wonder if this fn should remain in cart_if.py and rename it cart.py, in this case from cart import new_custome
        print('\n\t\t¡¡¡Registra una nueva/un nuevo cliente!!!\n')
        name = input('\t\tAnota su nombre: ')
        new_customer(current_customers, name)  
        
    elif accion == '3':
        print("\n\t\tVER COMANDAS")
        comanda = show_content(current_customers)
        if len(comanda) < 1:
            print("\n\t\tAún no se agrega nada a la comanda.")
            break
        else:
            print(f"\n\t\tComanda de {comanda[0]}\n")
            acc = 0
            for i, item in enumerate(comanda):
                if i == 0:
                    continue
                print(f"\t\t{comanda[i][0]:<25} ${comanda[i][1]:.2f}")
                acc += comanda[i][1]
            print(f"\t\tTotal:\t\t\t  ${acc:.2f}")


print("\t¡HASTA PRONTO!\n")
