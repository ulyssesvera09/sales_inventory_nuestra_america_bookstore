# This interface offers 
#import busqueda_if
#from cart_fn import new_customer

print("\n\tBIENVENIDA/X AL GESTOR DE LA LIBRERIA 'NUESTRA AMERICA'")

current_customers = []

def new_customer(customers: list, new_customer: str):
    new_list = []
    new_list.append(new_customer)
    new_customer = new_list
    customers.append(new_customer)

def show_content(arr: list):
    print(f"\n\t\tNumero")
    for i, cont in enumerate(arr):
        print(f"\t\t{i+1:<10} {arr[i][0]:<20}")
    num = int(input('\n\t\tElige un numero: '))
    index = arr[num-1]
    print(f"\n\t\tElegiste {index[0]}")
    return index

while True:
    print("\n\tGESTOR")
    print("\n\t0. Cerrar el gestor; 1. Menu; 2. Crear carrito; 3. Realizar una busqueda; 4.  \n")
    accion = input("\tQue deseas hacer? ")
    print()
    if accion == '0':
        print('\n\tCerrando el gestor.')
        # Add a warning? 'You are leaving this interface. Are you sure?' / check the length of current_customers
        break

    elif accion == '1':
        #see menu
        drinks = [['americano', 38.0, 33.0], ['espresso', 33.0], ['cappuccino', 43.0, 38.0]]
        snacks = [['concha', 40.0], ['brownie', 35.0]]
        extras = [['l_deslactosada', 3.0], ['l_vegetal', 5.0], ['espresso', 5.0]]
        
        while True:
            # No customers registered
            print("\n\t\tMENU")
            if len(current_customers) == 0:
                print('\t\tAun no hay registro de clientes')
                name = input('\t\tEscibe el nombre de la nueva/el nuevo cliente: ')
                new_customer(current_customers, name)
                  
            print('\n\t\t0. Cerrar menu; 1. Bebidas; 2. Snacks \n')
            eleccion = input('\t\tElige: ')
            # close
            if eleccion == '0':
                # any message???
                print("\n\t\tSe termina la vista del menu. Volviendo a la pagina principal")
                break
            # drink
            elif eleccion == '1':
                drink = []
                choice = show_content(drinks)
                drink.append(choice[0])
                # big or small drink and optionally add an extra or serveral extras
                if len(choice) > 2:
                    size = int(input("\n\t\tGrande(1) o pequeno(2)? "))    
                else:
                    size = 1
                drink.append(choice[size])
                print()
                for i, extra in enumerate(extras):
                    print(f"\t\t{i+1:<10} {extra[0]:<15}")
                # if ext_num == '0', no extra added; else extras[i] is appended to drink or customer?
                ext_num = input("\n\t\tEscribe el numero o numeros separados por un espacio. No agregar extras (0): ")
                numbers = ext_num.split()
                for num in numbers:
                    if num == '0':
                        break
                    num = int(num) - 1
                    drink[0] += extras[num][0][:3] 
                    drink[1] += extras[num][1]
                customer = show_content(current_customers)
                customer.append(drink) 
            # snack
            elif eleccion == '2':
                # menu_fn
                snack = show_content(snacks)
                customer = show_content(current_customers)
                customer.append(snack)

    elif accion == '2':
        # wonder if this fn should remain in cart_if.py and rename it cart.py, in this case from cart import new_custome
        print('\n\t\tRegistra una nueva/un nuevo cliente!!!\n')
        name = input('\t\tAnota su nombre: ')
        new_customer(current_customers, name)  
        print('\n\t\tTodo en orden. Se agrego sin problemas\n')
        
    #elif accion == '3':
        #new query

print("\tHASTA PRONTO!\n")
