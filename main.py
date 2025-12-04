def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def factorial(n):
    if n < 0:
        return None
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado


def es_primo(num):
    if num <= 1:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False

    i = 3
    while i * i <= num:
        if num % i == 0:
            return False
        i += 2
    return True


def primeros_n_numeros_perfectos(n):
    perfectos = []
    numero = 2

    while len(perfectos) < n:
        suma = 1
        i = 2
        while i * i <= numero:
            if numero % i == 0:
                suma += i
                if i != numero // i:
                    suma += numero // i
            i += 1

        if numero != 1 and suma == numero:
            perfectos.append(numero)

        numero += 1

    return perfectos


def invertir_numero(num):

    negativo = num < 0
    n = abs(num)
    invertido = 0

    while n > 0:
        invertido = invertido * 10 + (n % 10)
        n //= 10

    return -invertido if negativo else invertido


def leer_entero(prompt):
    while True:
        s = input(prompt)
        try:
            return int(s)
        except ValueError:
            print("Entrada no válida. Ingrese un número entero.")


def menu():
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Cálculo de Fibonacci")
        print("2. Cálculo de Factorial")
        print("3. Determinar si un número es primo")
        print("4. Generar primeros N números perfectos")
        print("5. Generar el número invertido de un número")
        print("6. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            n = leer_entero("Ingrese la posición n (entero >= 0) para Fibonacci: ")
            if n < 0:
                print("Ingrese un entero mayor o igual a 0.")
            else:
                print(f"Fibonacci({n}) = {fibonacci(n)}")

        elif opcion == "2":
            n = leer_entero("Ingrese un número entero para calcular su factorial: ")
            resultado = factorial(n)
            if resultado is None:
                print("El factorial no está definido para números negativos.")
            else:
                print(f"{n}! = {resultado}")

        elif opcion == "3":
            num = leer_entero("Ingrese un número entero: ")
            if es_primo(num):
                print(f"{num} es primo.")
            else:
                print(f"{num} NO es primo.")

        elif opcion == "4":
            n = leer_entero("¿Cuántos números perfectos desea generar?: ")
            if n < 0:
                print("Ingrese un número no negativo.")
            elif n == 0:
                print("[]")
            else:
                print(f"Primeros {n} números perfectos: {primeros_n_numeros_perfectos(n)}")

        elif opcion == "5":
            num = leer_entero("Ingrese un número entero para invertirlo: ")
            print(f"El número invertido de {num} es {invertir_numero(num)}")

        elif opcion == "6":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu()
