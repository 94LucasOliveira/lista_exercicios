'''
17. Carrinho de Compras Avançado (Aulas 13, 16 e 20)
O que deve fazer: Criar uma lista de compras interativa onde os dados não se perdem.
A estrutura de dados principal será uma lista de dicionários: [{"produto": "Rato", "preco": 50,
"qtd": 2}, {"produto": "Teclado", ...}]
1. Desenvolva uma função adicionar_item() que pede o nome, o preço e a quantidade,
monta um dicionário e anexa à lista.
2. Desenvolva uma função calcular_total() que varre essa lista com um laço for, multiplicando
o preco pela qtd de cada item e somando a um total final.
3. No momento que o utilizador escolhe a opção "Sair", o script deve usar o json.dump() para
gravar a lista inteira num ficheiro carrinho.json.
'''

import json
import os

def adicionar_item(lista):
    """
    Pede o nome, preço e quantidade de um produto,
    cria um dicionário e anexa à lista.
    """
    print("\n--- Adicionar Novo Item ---")
    nome = input("Nome do produto: ")
    try:
        preco = float(input("Preço unitário: "))
        qtd = int(input("Quantidade: "))
        
        item = {
            "produto": nome,
            "preco": preco,
            "qtd": qtd
        }
        
        lista.append(item)
        print(f"Item '{nome}' adicionado com sucesso!")
    except ValueError:
        print("Erro: Preço deve ser um número e quantidade um número inteiro.")

def calcular_total(lista):
    """
    Varre a lista com um laço for, calcula o total de cada item
    e soma a um total final.
    """
    total_final = 0
    print("\n--- Carrinho de Compras ---")
    if not lista:
        print("O carrinho está vazio.")
        return 0
    
    for item in lista:
        subtotal = item["preco"] * item["qtd"]
        total_final += subtotal
        print(f"- {item['produto']}: {item['qtd']} x {item['preco']:.2f}R$ = {subtotal:.2f}R$")
    
    print(f"\nTOTAL FINAL: {total_final:.2f}R$")
    return total_final

def carregar_dados():
    """Carrega a lista do ficheiro JSON se ele existir."""
    if os.path.exists("carrinho.json"):
        try:
            with open("carrinho.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Erro ao carregar dados: {e}")
            return []
    return []

def guardar_dados(lista):
    """Grava a lista inteira num ficheiro JSON."""
    try:
        with open("carrinho.json", "w", encoding="utf-8") as f:
            json.dump(lista, f, indent=4, ensure_ascii=False)
        print("\nDados guardados em 'carrinho.json'.")
    except Exception as e:
        print(f"Erro ao guardar dados: {e}")

def menu():
    carrinho = carregar_dados()
    
    while True:
        print("\n=== LISTA DE COMPRAS INTERATIVA ===")
        print("1. Adicionar Item")
        print("2. Ver Carrinho e Total")
        print("3. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            adicionar_item(carrinho)
        elif opcao == "2":
            calcular_total(carrinho)
        elif opcao == "3":
            guardar_dados(carrinho)
            print("A sair... Até à próxima!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()
