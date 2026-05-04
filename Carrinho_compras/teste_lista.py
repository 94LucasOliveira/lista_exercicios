import json
import os
from Carrinho_compras.lista_compras import adicionar_item, calcular_total, guardar_dados

def teste_logica():
    carrinho = []
    
    # Simular adição manual para teste de cálculo
    carrinho.append({"produto": "Rato", "preco": 50.0, "qtd": 2})
    carrinho.append({"produto": "Teclado", "preco": 100.0, "qtd": 1})
    
    # Testar cálculo
    total = calcular_total(carrinho)
    assert total == 200.0, f"Erro no cálculo: esperado 200.0, obtido {total}"
    print("Teste de cálculo: OK")
    
    # Testar gravação
    guardar_dados(carrinho)
    assert os.path.exists("carrinho.json"), "Erro: ficheiro carrinho.json não foi criado"
    
    with open("carrinho.json", "r") as f:
        dados = json.load(f)
        assert len(dados) == 2
        assert dados[0]["produto"] == "Rato"
    print("Teste de persistência JSON: OK")

if __name__ == "__main__":
    teste_logica()
