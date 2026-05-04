'''
20. Mini-Sistema Escolar Modular (Integração Total)
O que deve fazer: Este é o mini-projeto final para testar tudo. Deve ter um menu em ciclo,
funções bem definidas e salvar dados no final.
Crie um ficheiro escola.py. A lista global alunos armazenará dados no formato: {"nome": string,
"nota": float}.
O menu principal deve ter estas opções interativas:
1. Adicionar Aluno: Pede nome e nota. Crie uma validação rígida aqui: a nota tem de ser
convertida para float e o Python não pode aceitar valores abaixo de 0 ou acima de 10 (use
loop cego até ele digitar uma nota válida).
2. Listar Aprovados: Percorre a lista alunos com um laço for. Se a chave 'nota' do dicionário
do aluno for >= 7, imprime o nome dele.
3. Listar Reprovados: Mesma lógica da opção anterior, mas avaliando < 7.
4. Exportar Dados: Grava a lista completa em formato JSON no disco (turma.json).
5. Sair: Encerra o programa de forma elegante.
Requisito de Ouro: O código do menu não deve ser um "linguição" gigante. Construa
funções separadas (adicionar(), mostrar_aprovados(), etc.) e apenas chame essas funções
dentro da lógica do menu.
'''

import json
import os

# Lista global para armazenar os alunos
alunos = []

def adicionar_aluno():
    """Pede nome e nota com validação rígida (0-10)."""
    print("\n--- Adicionar Novo Aluno ---")
    nome = input("Nome do aluno: ")
    
    while True:
        try:
            nota = float(input("Nota do aluno (0 a 10): "))
            if 0 <= nota <= 10:
                break
            else:
                print("Erro: A nota deve estar entre 0 e 10.")
        except ValueError:
            print("Erro: Por favor, insira um valor numérico para a nota.")
    
    aluno = {"nome": nome, "nota": nota}
    alunos.append(aluno)
    print(f"Aluno '{nome}' adicionado com sucesso!")

def listar_aprovados():
    """Lista alunos com nota >= 7."""
    print("\n--- Lista de Alunos Aprovados (Nota >= 7) ---")
    encontrou = False
    for aluno in alunos:
        if aluno['nota'] >= 7:
            print(f"- {aluno['nome']} (Nota: {aluno['nota']})")
            encontrou = True
    
    if not encontrou:
        print("Nenhum aluno aprovado até ao momento.")

def listar_reprovados():
    """Lista alunos com nota < 7."""
    print("\n--- Lista de Alunos Reprovados (Nota < 7) ---")
    encontrou = False
    for aluno in alunos:
        if aluno['nota'] < 7:
            print(f"- {aluno['nome']} (Nota: {aluno['nota']})")
            encontrou = True
    
    if not encontrou:
        print("Nenhum aluno reprovado até ao momento.")

def exportar_dados():
    """Grava a lista de alunos num ficheiro JSON."""
    try:
        with open("turma.json", "w", encoding="utf-8") as f:
            json.dump(alunos, f, indent=4, ensure_ascii=False)
        print("\nDados exportados com sucesso para 'turma.json'.")
    except Exception as e:
        print(f"Erro ao exportar dados: {e}")

def carregar_dados():
    """Carrega dados existentes do ficheiro JSON no arranque."""
    global alunos
    if os.path.exists("turma.json"):
        try:
            with open("turma.json", "r", encoding="utf-8") as f:
                alunos = json.load(f)
            print(f"Dados carregados: {len(alunos)} alunos encontrados.")
        except Exception as e:
            print(f"Erro ao carregar dados: {e}")

def exibir_menu():
    """Mostra o menu e gere as opções."""
    carregar_dados()
    
    while True:
        print("\n=== MINI-SISTEMA ESCOLAR MODULAR ===")
        print("1. Adicionar Aluno")
        print("2. Listar Aprovados")
        print("3. Listar Reprovados")
        print("4. Exportar Dados (turma.json)")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            adicionar_aluno()
        elif opcao == "2":
            listar_aprovados()
        elif opcao == "3":
            listar_reprovados()
        elif opcao == "4":
            exportar_dados()
        elif opcao == "5":
            print("A encerrar o sistema de forma elegante... Até breve!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    exibir_menu()
