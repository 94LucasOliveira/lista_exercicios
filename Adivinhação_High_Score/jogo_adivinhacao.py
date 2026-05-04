'''
19. Adivinhação com High Score (Aulas 09, 17 e 20)
O que deve fazer: Atualizar o projeto de adivinhação. O jogo escolhe um número entre 1 e 100
e o utilizador vai tentando adivinhar com dicas de "Maior" ou "Menor".
O diferencial:
1. No início do script, leia o ficheiro score.json. Ele deve conter apenas um número (o seu
recorde de tentativas).
2. Vá somando as suas tentativas no jogo atual.
3. Quando ganhar, se tiver ganho em menos tentativas que o recorde antigo (Ex: Ganhou em
4 tentativas e o recorde era 7), mostre a mensagem: "NOVO RECORDE!". Grave o número
4 no score.json substituindo o antigo.
4. Previna falhas: Use um loop cego de validação (while True com try/except) para que se o
utilizador digitar a letra "A" na hora do seu palpite, o jogo diga "Apenas números" em vez
de quebrar e estragar a jogada.
'''

import json
import random
import os

def carregar_recorde():
    """Lê o recorde do ficheiro score.json. Retorna um número grande se não existir."""
    if os.path.exists("score.json"):
        try:
            with open("score.json", "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, ValueError):
            return float('inf')
    return float('inf')

def salvar_recorde(novo_recorde):
    """Guarda o novo recorde no ficheiro score.json."""
    with open("score.json", "w") as f:
        json.dump(novo_recorde, f)

def jogar():
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    recorde_atual = carregar_recorde()
    
    print("\n=== JOGO DA ADIVINHAÇÃO ===")
    if recorde_atual == float('inf'):
        print("Ainda não existe um recorde. Tenta estabelecer um!")
    else:
        print(f"O recorde atual é de {recorde_atual} tentativas.")
    
    print("Estou a pensar num número entre 1 e 100...")

    while True:
        # Loop de validação para entrada do utilizador
        while True:
            try:
                palpite = int(input("\nQual é o teu palpite? "))
                break # Sai do loop de validação se for um número inteiro
            except ValueError:
                print("Erro: Apenas números são permitidos! Tenta novamente.")
        
        tentativas += 1
        
        if palpite < numero_secreto:
            print("Dica: O número secreto é MAIOR.")
        elif palpite > numero_secreto:
            print("Dica: O número secreto é MENOR.")
        else:
            print(f"\nPARABÉNS! Adivinhaste o número {numero_secreto} em {tentativas} tentativas.")
            
            # Verificar se é um novo recorde
            if tentativas < recorde_atual:
                print("🔥 NOVO RECORDE! 🔥")
                salvar_recorde(tentativas)
            else:
                print(f"O recorde atual permanece: {recorde_atual} tentativas.")
            break

if __name__ == "__main__":
    while True:
        jogar()
        continuar = input("\nQueres jogar novamente? (s/n): ").lower()
        if continuar != 's':
            print("Obrigado por jogares! Até à próxima.")
            break
