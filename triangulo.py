print("=== Verificador de Triângulos ===")

lado1 = int(input("Informe o primeiro lado: "))
lado2 = int(input("Informe o segundo lado: "))
lado3 = int(input("Informe o terceiro lado: "))

forma_triangulo = (
    lado1 + lado2 > lado3 and
    lado1 + lado3 > lado2 and
    lado2 + lado3 > lado1
)

if forma_triangulo:

    if lado1 == lado2 and lado2 == lado3:
        tipo = "Equilátero"

    elif lado1 != lado2 and lado1 != lado3 and lado2 != lado3:
        tipo = "Escaleno"

    else:
        tipo = "Isósceles"

    print("\nResultado:", tipo)

else:
    print("\nResultado: Não forma um triângulo.")
