import json

try:
    with open("habitos.json", "r") as file:
        habitos = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    habitos = {}

#VEMOS
def ver_habitos():
        if not habitos:
            print("No has marcado ningun habito.")
            return
        for i,(habito,dias) in enumerate(sorted(habitos.items(),key = lambda x: x[1],reverse = True),start = 1):
            print(f" {i}) Cumpliste {habito} por {dias} dias")


#GUARDAMOS
def guardar_habitos():
    with open("habitos.json", "w") as file: 
        json.dump(habitos,file,indent = 4)


#MARCAR HABITO:

def agregar_habito():
    habit_name = input("Nombre:").strip().lower()
    if not habit_name:
            print("El nombre no puede estar vacio.")
            return
    
    if habit_name not in habitos:
            habitos[habit_name] = 0
            guardar_habitos()
            print("Habito guardado.")
    else: 
        print("Este habito ya existe.")

def marcar_habitos():
    check_habit = input("Nombre:").strip().lower()
    if check_habit in habitos:
        habitos[check_habit] += 1
        guardar_habitos()
        print("Habito marcado.")
    else:
        print("Este habito no existe.")


def eliminar():
    if not habitos:
        print("No has marcado ningun habito.")
        return
    
    for i,habito in enumerate(habitos.keys(),start = 1):
        print(f" {i}) {habito}")
    
    try:
        check_habit = int(input("Numero:"))
        lista_habitos = list(habitos.keys())
        if 1 <= check_habit <= len(lista_habitos):
            name = lista_habitos[check_habit - 1]
            del habitos[name]
            guardar_habitos()
            print(f"El habito {name} ha sido eliminado.")
        else:
            print("Este habito no existe.")
    except ValueError:
        print("Entrada invalida.")


#MENU
while True:
    print("Menu de opciones:\n")
    print("1) Agregar habito")
    print("2) Marcar habito")
    print("3) Ver progreso")
    print("4) Eliminar habito")
    print("5) Salir\n")
    options = input("Elige una opcion: ")

    if options == "1":
        agregar_habito()
    elif options == "2":
        marcar_habitos()
    elif options == "3":
        ver_habitos()
    elif options == "4":
        eliminar()
    elif options == "5":
        break
    else:
        print("Opcion no valida.")