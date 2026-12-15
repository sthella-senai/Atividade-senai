# Função que converte a temperatura de graus Celsius para Fahrenheit
def celsius_para_fahrenheit(c):
    return (c * 9 / 5) + 32 


# Função que converte a distância de quilômetros para milhas
def km_para_milhas(km):
    return km * 0.621371


# Função que converte a massa de quilogramas para libras
def kg_para_libras(kg):
    return kg * 2.20462

# Função principal que exibe o menu interativo e controla o fluxo do programa
def menu():
    while True:
        print("\n=== CONVERSOR DE UNIDADES ===")
        print("1. Celsius para Fahrenheit")
        print("2. Quilômetros para Milhas")
        print("3. Quilogramas para Libras")
        print("0. Sair")


        opcao = input("Escolha uma opção: ")


        if opcao == "1":
            c = float(input("Digite a temperatura em °C: "))
            resultado = celsius_para_fahrenheit(c)
            print(f"{c}°C equivale a {resultado:.2f}°F")


        elif opcao == "2":
            km = float(input("Digite a distância em km: "))
            resultado = km_para_milhas(km)
            print(f"{km} km equivale a {resultado:.2f} milhas")


        elif opcao == "3":
            kg = float(input("Digite o peso em kg: "))
            resultado = kg_para_libras(kg)
            print(f"{kg} kg equivale a {resultado:.2f} libras")


        elif opcao == "0":
            print("Encerrando o programa. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


# Inicia o programa chamando o menu diretamente
menu()