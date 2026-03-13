# Programa para ler um número de 0 a 9999 e mostrar os dígitos

numero = int(input("Digite um número entre 0 e 9999: "))

# Garantindo que o número esteja no intervalo
if 0 <= numero <= 9999:
    # Transformando em string para facilitar a separação
    numero_str = str(numero).zfill(4)  # completa com zeros à esquerda

    print(f"Unidade: {numero_str[3]}")
    print(f"Dezena: {numero_str[2]}")
    print(f"Centena: {numero_str[1]}")
    print(f"Milhar: {numero_str[0]}")
else:
    print("Número fora do intervalo permitido!")
