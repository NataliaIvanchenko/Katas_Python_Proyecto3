"""Soluciones sencillas para las Katas de Python de ThePower."""

from functools import reduce
import math


# 1. Recibe un texto y devuelve cuántas veces aparece cada carácter,
#    sin contar los espacios.
def contar_caracteres(texto):
    frecuencias = {}
    for letra in texto:
        if not letra.isspace():
            frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias


# 2. Usa map() para crear una lista con el doble de cada número.
def doblar_numeros(numeros):
    return list(map(lambda numero: numero * 2, numeros))


# 3. Devuelve las palabras que contienen la palabra objetivo.
def palabras_que_contienen(palabras, objetivo):
    return [palabra for palabra in palabras if objetivo in palabra]


# 4. Usa map() para restar los valores correspondientes de dos listas.
def restar_listas(lista_a, lista_b):
    if len(lista_a) != len(lista_b):
        raise ValueError("Las dos listas deben tener la misma longitud.")
    return list(map(lambda a, b: a - b, lista_a, lista_b))


# 5. Calcula la media y devuelve (media, estado). La nota para aprobar
#    es opcional y, si no se indica, vale 5.
def calcular_estado(notas, nota_aprobado=5):
    if not notas:
        raise ValueError("La lista de notas no puede estar vacía.")
    media = sum(notas) / len(notas)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return media, estado


# 6. Calcula el factorial de un entero no negativo usando recursividad.
def factorial(numero):
    if not isinstance(numero, int) or isinstance(numero, bool) or numero < 0:
        raise ValueError("El número debe ser un entero no negativo.")
    if numero == 0:
        return 1
    return numero * factorial(numero - 1)


# 7. Usa map() para convertir cada elemento de una lista de tuplas a texto.
def tuplas_a_texto(tuplas):
    return list(map(str, tuplas))


# 8. Pide dos números, los divide y controla entradas no numéricas
#    y la división entre cero.
def division_interactiva():
    try:
        numero_a = float(input("Escribe el primer número: "))
        numero_b = float(input("Escribe el segundo número: "))
        resultado = numero_a / numero_b
    except ValueError:
        print("Debes escribir números válidos.")
    except ZeroDivisionError:
        print("No se puede dividir entre cero.")
    else:
        print("La división se ha realizado correctamente:", resultado)


# 9. Usa filter() para quitar de la lista las mascotas indicadas
#    en el enunciado.
def filtrar_mascotas(mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda mascota: mascota not in prohibidas, mascotas))


# 10. Calcula el promedio; si la lista está vacía, lanza una excepción propia.
class ListaVaciaError(Exception):
    """Error que indica que no hay números para calcular el promedio."""


def promedio_con_error(numeros):
    if not numeros:
        raise ListaVaciaError("No se puede calcular el promedio de una lista vacía.")
    return sum(numeros) / len(numeros)


# 11. Pide la edad y controla que sea numérica y esté entre 0 y 120.
def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError
    except ValueError:
        print("Introduce una edad válida entre 0 y 120.")
        return None
    print("Edad válida:", edad)
    return edad


# 12. Usa map() para devolver la longitud de cada palabra de una frase.
def longitudes_de_palabras(frase):
    return list(map(len, frase.split()))


# 13. Quita caracteres repetidos y usa map() para devolver
#     una tupla (mayúscula, minúscula) por carácter.
def pares_mayuscula_minuscula(caracteres):
    unicos = list(dict.fromkeys(caracteres))
    return list(map(lambda letra: (letra.upper(), letra.lower()), unicos))


# 14. Usa filter() para devolver palabras que empiezan por una letra.
def palabras_que_empiezan(palabras, letra):
    letra = letra.lower()
    return list(filter(lambda palabra: palabra.lower().startswith(letra), palabras))


# 15. Usa lambda para sumar 3 a cada número.
def sumar_tres(numeros):
    sumar = lambda numero: numero + 3
    return list(map(sumar, numeros))


# 16. Usa filter() para devolver las palabras de más de n letras.
def palabras_mas_largas_que(texto, n):
    return list(filter(lambda palabra: len(palabra) > n, texto.split()))


# 17. Usa reduce() para unir una lista de dígitos en un número.
def digitos_a_numero(digitos):
    if any(not isinstance(d, int) or isinstance(d, bool) or d < 0 or d > 9 for d in digitos):
        raise ValueError("Cada elemento debe ser un dígito entero entre 0 y 9.")
    return reduce(lambda numero, digito: numero * 10 + digito, digitos, 0)


# 18. Usa filter() para quedarse con estudiantes cuya calificación
#     sea igual o superior a 90.
def estudiantes_con_nota_alta(estudiantes):
    return list(filter(lambda estudiante: estudiante["calificacion"] >= 90, estudiantes))


# 19. Usa lambda y filter() para devolver solo los números impares.
def filtrar_impares(numeros):
    return list(filter(lambda numero: numero % 2 != 0, numeros))


# 20. Usa filter() para quedarse solo con valores de tipo entero.
def filtrar_enteros(valores):
    # type(...) evita contar True y False como enteros.
    return list(filter(lambda valor: type(valor) is int, valores))


# 21. Usa lambda para calcular el cubo de un número.
cubo = lambda numero: numero ** 3


# 22. Usa reduce() para multiplicar todos los valores de una lista.
def producto_total(numeros):
    return reduce(lambda total, numero: total * numero, numeros, 1)


# 23. Usa reduce() para concatenar las palabras de una lista.
def concatenar_palabras(palabras):
    return reduce(lambda texto, palabra: texto + palabra, palabras, "")


# 24. Usa reduce() para restar, en orden, los valores de la lista.
def diferencia_total(numeros):
    if not numeros:
        return 0
    return reduce(lambda total, numero: total - numero, numeros)


# 25. Cuenta los caracteres de un texto, incluidos espacios y signos.
def contar_caracteres_texto(texto):
    return len(texto)


# 26. Usa lambda para calcular el resto de una división.
resto = lambda numero_a, numero_b: numero_a % numero_b


# 27. Calcula el promedio de una lista de números.
def promedio(numeros):
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")
    return sum(numeros) / len(numeros)


# 28. Devuelve el primer elemento que aparece repetido; si no hay,
#     devuelve None.
def primer_duplicado(elementos):
    vistos = set()
    for elemento in elementos:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None


# 29. Convierte el valor a texto y sustituye por # todo salvo los
#     últimos cuatro caracteres.
def enmascarar_valor(valor):
    texto = str(valor)
    cantidad_a_tapar = max(0, len(texto) - 4)
    return "#" * cantidad_a_tapar + texto[cantidad_a_tapar:]


# 30. Comprueba si dos palabras son anagramas (sin distinguir mayúsculas
#     y sin tener en cuenta espacios).
def son_anagramas(palabra_a, palabra_b):
    letras_a = sorted(palabra_a.replace(" ", "").lower())
    letras_b = sorted(palabra_b.replace(" ", "").lower())
    return letras_a == letras_b


# 31. Pide una lista de nombres y un nombre a buscar. Si no aparece,
#     lanza una excepción.
def buscar_nombre_interactivo():
    nombres = input("Escribe nombres separados por comas: ").split(",")
    nombres = [nombre.strip() for nombre in nombres]
    buscado = input("¿Qué nombre quieres buscar? ").strip()
    if buscado not in nombres:
        raise LookupError("El nombre no está en la lista.")
    print("El nombre se ha encontrado.")
    return True


# 32. Busca a una persona en una lista de empleados y devuelve su puesto;
#     si no está, devuelve un mensaje.
def buscar_puesto(nombre_completo, empleados):
    for empleado in empleados:
        if empleado["nombre_completo"] == nombre_completo:
            return empleado["puesto"]
    return "La persona no trabaja aquí."


# 33. Usa lambda para sumar los elementos correspondientes de dos listas.
def sumar_listas(lista_a, lista_b):
    if len(lista_a) != len(lista_b):
        raise ValueError("Las dos listas deben tener la misma longitud.")
    return list(map(lambda a, b: a + b, lista_a, lista_b))


# 34. Define un árbol con tronco y ramas, y métodos para hacerlas crecer,
#     añadir o quitar ramas y consultar sus medidas.
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [longitud + 1 for longitud in self.ramas]

    def quitar_rama(self, posicion):
        # Las posiciones de una lista empiezan en 0.
        if posicion < 0 or posicion >= len(self.ramas):
            raise IndexError("No existe una rama en esa posición.")
        self.ramas.pop(posicion)

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas.copy(),
        }


# 36. Define UsuarioBanco con nombre, saldo y cuenta corriente. Permite
#     retirar, recibir una transferencia y añadir dinero.
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        if saldo < 0:
            raise ValueError("El saldo inicial no puede ser negativo.")
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise ValueError("El usuario no tiene cuenta corriente.")
        if cantidad <= 0 or cantidad > self.saldo:
            raise ValueError("La cantidad no es válida o supera el saldo disponible.")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        # El dinero se envía desde otro_usuario al usuario actual.
        if not self.cuenta_corriente or not otro_usuario.cuenta_corriente:
            raise ValueError("Los dos usuarios deben tener cuenta corriente.")
        if cantidad <= 0 or cantidad > otro_usuario.saldo:
            raise ValueError("La transferencia no es válida o supera el saldo disponible.")
        otro_usuario.saldo -= cantidad
        self.saldo += cantidad

    def agregar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        self.saldo += cantidad


# 37. Cuenta palabras, reemplaza palabras o elimina palabras según la opción.
def contar_palabras(texto):
    frecuencias = {}
    for palabra in texto.split():
        palabra = palabra.strip(".,!?;:").lower()
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
    return frecuencias


def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    palabras = texto.split()
    resultado = [palabra_nueva if palabra == palabra_original else palabra for palabra in palabras]
    return " ".join(resultado)


def eliminar_palabra(texto, palabra_a_eliminar):
    palabras = texto.split()
    resultado = [palabra for palabra in palabras if palabra != palabra_a_eliminar]
    return " ".join(resultado)


def procesar_texto(texto, opcion, *argumentos):
    if opcion == "contar" and len(argumentos) == 0:
        return contar_palabras(texto)
    if opcion == "reemplazar" and len(argumentos) == 2:
        return reemplazar_palabras(texto, argumentos[0], argumentos[1])
    if opcion == "eliminar" and len(argumentos) == 1:
        return eliminar_palabra(texto, argumentos[0])
    raise ValueError("Usa contar, reemplazar (palabra vieja y nueva) o eliminar (palabra).")


# 38. Clasifica una hora como noche, día o tarde. Se toma día como 06-12,
#     tarde como 13-20 y noche como 21-05.
def momento_del_dia(hora):
    if not isinstance(hora, int) or hora < 0 or hora > 23:
        raise ValueError("La hora debe ser un entero entre 0 y 23.")
    if 6 <= hora <= 12:
        return "día"
    if 13 <= hora <= 20:
        return "tarde"
    return "noche"


# 39. Convierte una nota de 0 a 100 en la calificación indicada.
def calificacion_en_texto(nota):
    if nota < 0 or nota > 100:
        raise ValueError("La nota debe estar entre 0 y 100.")
    if nota <= 69:
        return "insuficiente"
    if nota <= 79:
        return "bien"
    if nota <= 89:
        return "muy bien"
    return "excelente"


# 40. Calcula el área de un rectángulo, círculo o triángulo. Los datos
#     llegan en una tupla: (ancho, alto), (radio) o (base, alto).
def calcular_area(figura, datos):
    if figura == "rectangulo" and len(datos) == 2:
        return datos[0] * datos[1]
    if figura == "circulo" and len(datos) == 1:
        return math.pi * datos[0] ** 2
    if figura == "triangulo" and len(datos) == 2:
        return datos[0] * datos[1] / 2
    raise ValueError("Figura desconocida o cantidad de datos incorrecta.")


# 41. Pide el precio y, si hay cupón, un descuento en euros. Solo aplica
#     descuentos positivos y el precio final no baja de cero.
def calcular_compra_con_descuento():
    try:
        precio = float(input("Precio original: "))
        if precio < 0:
            raise ValueError
        tiene_cupon = input("¿Tienes cupón? (sí/no): ").strip().lower()
        if tiene_cupon == "sí" or tiene_cupon == "si":
            descuento = float(input("Importe del descuento en euros: "))
            if descuento > 0:
                precio = max(0, precio - descuento)
        print("Precio final:", round(precio, 2), "€")
        return precio
    except ValueError:
        print("Introduce un precio y un descuento válidos.")
        return None


def precio_final(precio, tiene_cupon=False, descuento=0):
    if precio < 0 or descuento < 0:
        raise ValueError("El precio y el descuento no pueden ser negativos.")
    if tiene_cupon and descuento > 0:
        return max(0, precio - descuento)
    return precio


if __name__ == "__main__":
    # Ejemplos rápidos para comprobar algunas funciones sin pedir datos.
    print("Frecuencias:", contar_caracteres("hola mundo"))
    print("Dobles:", doblar_numeros([1, 2, 3]))
    print("Factorial de 5:", factorial(5))
    print("Árbol nuevo:", Arbol().info_arbol())
    print("Precio con descuento:", precio_final(50, True, 15), "€")
