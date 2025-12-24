# Desafio de Projeto: Utilizando o GitHub Copilot
# Objetivo: Criar funções utilitárias em Python com auxílio da IA

# 1. Função para verificar se um número é par ou ímpar
def verificar_par_impar(numero):
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"

# 2. Função para inverter uma string (Ex: "Python" -> "nohtyP")
def inverter_string(texto):
    return texto[::-1]

# 3. Testando as funções
if __name__ == "__main__":
    print(f"O número 10 é: {verificar_par_impar(10)}")
    print(f"Texto invertido: {inverter_string('OpenAI')}")