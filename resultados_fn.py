# This fn takes two arguments: the name of the list (csv file) and the pattern to search through it
# After that that, it returns an array

# There is no need to provide several list names but only the pattern
# Eventually it would be a possibility to add a second fn which takes several patterns

def match_list(lista: str, pattern: str):
    matches = []
    with open(lista) as new_file:
        for line in new_file:
            if ',' not in line or pattern not in line:
                continue
            line = line.replace('\n', '')
            elements = line.split(',')
            #print(f"\tAutora o autor: {elements[0]}, obra: {elements[1]}, precio: {elements[2]}, ejemplares: {elements[3]} \n")
            elements[0] = elements[0].split('_')
            author = [el.capitalize() for el in elements[0]]
            elements[0] = ' '.join(author)
            elements[1] = elements[1].replace('_', ' ').capitalize()
            #elements[2] = int(elements[2])
            matches.append(elements)
    return matches
