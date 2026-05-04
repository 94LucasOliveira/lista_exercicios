'''
18. Analisador de Logs de Servidor (Aulas 11, 13 e 18)
O que deve fazer: Dada a lista estática a seguir (que simula erros num site):
logs = [("10:00", 200), ("10:01", 404), ("10:02", 200), ("10:03", 500), ("10:04", 404)]
1. Crie um dicionário vazio que funcionará como contador de frequência: frequencia = {}.
2. Itere sobre a lista de tuplas com um laço for hora, codigo in logs:.
3. Verifique: Se o codigo (ex: 404) já for uma chave no dicionário, some +1. Se não, crie a
chave no dicionário com o valor 1.
4. No final, imprima o dicionário final para ver algo como: {200: 2, 404: 2, 500: 1}.
'''


# Lista estática de logs (hora, código HTTP)
logs = [("10:00", 200), ("10:01", 404), ("10:02", 200), ("10:03", 500), ("10:04", 404)]

# 1. Dicionário vazio para contador de frequência
frequencia = {}

# 2. Iterar sobre a lista de tuplas
for hora, codigo in logs:
    # 3. Verificar e atualizar a frequência do código
    if codigo in frequencia:
        frequencia[codigo] += 1
    else:
        frequencia[codigo] = 1

# 4. Imprimir o dicionário final
print("--- Frequência de Códigos de Log ---")
print(frequencia)
