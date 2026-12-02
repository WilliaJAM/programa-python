#Datos Iniciales
USER_SESSIONS = [
    ("001", 120, 3),
    ("002", 50, 1),
    ("003", 200, 9),
    ("004", 40, 2),
    ("005", 181, 9),
    ("006", 10, 1),
    ("007", 300, 1),
    ("008", 600, 5),
    ("009", 230, 2),
    ("010", 100, 1),
]

# Itera sobre la lista y retorna otra lista con las clasificaciones de los usuarios.
def commitment_level(session_list: list) -> list[tuple]:

    #Almacena los usuarios clasificados
    classification = []
    #Recorre la lista y clasifica cada usuario
    for user in session_list:
        if user[1] > 180 and user[2] > 8:
            classification.append((user[0], "Alto"))
        elif user[1] < 60 or user[2] < 3:
            classification.append((user[0], "Bajo"))
        else:
            classification.append((user[0], "Medio"))

    return classification


# Genera la tabla con el ID y el nivel de compromiso
def generate_a_report(list_filtered: list):

    print("|---------------INFORME DE USUARIOS----------------|")
    print("|            ID           |   Nivel de compromiso  |")
    print("|--------------------------------------------------|")

    #Itera sobre la lista e imprime los datos para el informe
    for user in list_filtered:
        print(
            f"|         {user[0]}             |           {user[1]+' ' if len(user[1]) == 4  else user[1]}        |"
        )
        print("|--------------------------------------------------|")

#Llama a las funciones
generate_a_report(commitment_level(USER_SESSIONS))
