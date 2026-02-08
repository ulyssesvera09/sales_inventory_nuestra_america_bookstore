# This intarface contains a fn which takes a list and a string as arguments and appends a 'new customer' in it

def new_customer(customers: list, new_customer: str):
    new_list = []
    new_customer = new_list
    customers.append(new_customer)
    return customers

print('\n\t\tFelicidades, una nueva/un nuevo cliente!!!\n')
name = input('\t\tAnota su nombre: ')
new_customer(customers, name)  # Probably it is better if this interface is direct on the gestor_if.py
print('\n\t\tTodo en orden. Se agrego sin problemas\n')
