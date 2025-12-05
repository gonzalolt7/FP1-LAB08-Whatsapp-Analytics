from collections import namedtuple, Counter, defaultdict
from datetime import date,time

# Nombres de los días de la semana
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

Mensaje = namedtuple('Mensaje', ['fecha', 'hora', 'usuario', 'texto'])

def calcula_rango_fechas(mensajes: list[Mensaje])-> tuple[date, date] | None:
    """
    Devuelve el rango de fechas de los mensajes recibidos.

    Parametros:
    mensajes (list[Mensaje]): Lista de mensajes (ordenados cronológicamente).

    Devuelve:
    tuple[date, date] | None: Tupla con la fecha del primer y último mensaje, o None si la lista está vacía.
    """
    mensaje_inicial=mensajes[0]
    mensaje_final=mensajes[-1]
    if mensajes==[]:
        return None
    else:
        return mensaje_inicial[0], mensaje_final[0]
    # TODO: Ejercicio 1
    pass

def filtra_mensajes_por_fechas(mensajes: list[Mensaje], fecha_inicio: date|None=None, fecha_fin: date|None=None) -> list[Mensaje]:
    """
    Filtra los mensajes comprendidos entre dos fechas (inclusive). Si
    alguna de las fechas es None, no se aplica ese límite.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    fecha_inicio (date|None): Fecha de inicio (inclusive) o None.
    fecha_fin (date|None): Fecha de fin (inclusive) o None.

    Devuelve:
    list[Mensaje]: Lista de mensajes filtrados.
    """
    lista_final=[]
    if fecha_inicio==None and fecha_fin==None:
        return mensajes
    elif fecha_inicio==None and not fecha_fin==None:
        for mensaje in mensajes:
            if mensaje[0]<=fecha_fin:
                lista_final.append(mensaje)
    elif not fecha_inicio==None and fecha_fin==None:
        for mensaje in mensajes:
            if fecha_inicio<=mensaje[0]:
                lista_final.append(mensaje)
    elif not fecha_inicio==None and not fecha_fin==None:
        for mensaje in mensajes:
            if fecha_inicio<=mensaje[0]<=fecha_fin:
                lista_final.append(mensaje)
    return lista_final
#Hacerlo mejor dividiendo, primero el if del lista_inicial, liata_inicial==None or f_inicial<=mensajes, y despues el if del lista_final
    # TODO: Ejercicio 2
    pass

def cuenta_mensajes_por_usuario(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por usuario.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por usuario.
    """
    contador=[]
    for mensaje in mensajes:
        contador.append(mensaje[2])
    res=Counter(contador)
    return res
    # TODO: Ejercicio 3.1
    pass

def cuenta_mensajes_por_hora(mensajes: list[Mensaje]) -> dict[int, int]:
    """
    Devuelve un diccionario con el número de mensajes por hora del día (0-23).

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[int, int]: Diccionario con el conteo de mensajes por hora.
    """   
    contador=[] 
    for mensaje in mensajes:
        hora=mensaje[1]
        contador.append(int(hora.hour))
    res=Counter(contador)
    return res
    # TODO: Ejercicio 3.2
    pass
    
def cuenta_mensajes_por_dia_semana(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por día de la semana.
    Las claves deben ser los nombres de los días: Lunes, Martes...

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por día de la semana.
    """
    contador=[]
    for mensaje in mensajes:
        fecha=mensaje[0]
        contador.append(DIAS_SEMANA[fecha.weekday()])
    res=Counter(contador)
    return res
    # TODO: Ejercicio 3.3
    pass

def calcula_longitud_media_por_usuario(mensajes: list[Mensaje]) -> dict[str, float]:
    """
    Devuelve un diccionario con la longitud media de los mensajes por usuario.

    Parámetros: 
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, float]: Diccionario con la longitud media de los mensajes por usuario.
    """
    res={}
    sumador = 0
    longitudes_mensajes=defaultdict(list)
    for m in mensajes:
        longitudes_mensajes[m[2]].append(len(m[3]))
    for usuario , n in longitudes_mensajes.items():
        res[usuario]=sum(n)/len(n)
    return res


    # TODO: Ejercicio 4
pass

def detecta_dia_mas_activo(mensajes: list[Mensaje]) -> tuple[date, int]|None:
    """Devuelve una tupla (fecha, numero_mensajes) del día con más actividad.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    tuple[date, int]|None: Tupla con la fecha y el número de mensajes, o None si no hay mensajes.
    """
    fechas=[]
    if mensajes==[]:
        return None
    else:
        for m in mensajes:
            fechas.append(m[0])
        diccionario=Counter(fechas)
        res=diccionario.most_common(1)
        return res[0][0],res[0][1]
    
    # TODO: Ejercicio 5
pass

def analiza_palabras_caracteristicas(mensajes: list[Mensaje], usuario: str, n: int = 100) -> list[tuple[str, int]]:
    """
    Devuelve un diccionario con las n palabras más características de un usuario y sus recuentos. 
    Los recuentos se calculan sumando las apariciones de las palabras en mensajes del usuario y restando las 
    apariciones de esas palabras en mensajes de otros usuarios.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    usuario (str): Nombre del usuario a analizar.
    n (int): Número de palabras más frecuentes a devolver.

    Devuelve:
    list[tuple[str, int]]: Lista con las n palabras más frecuentes y su conteo.
    """
    lista_palabras=[]
    contador=Counter()
    for m in mensajes:
        if m[2]==usuario:
            cadena= m[3].lower()
            cadena= cadena.split()
            for m_lista in cadena:
                if m_lista.isalpha():
                    lista_palabras.append(m_lista)
    contador.update(lista_palabras)
    return contador.most_common(n)

    # TODO: Ejercicio 6
    pass
