import json
import os
from jogo_adivinhacao import carregar_recorde, salvar_recorde

def test_score_persistence():
    # Limpar ficheiro de teste anterior
    if os.path.exists("score.json"):
        os.remove("score.json")
    
    # Testar carregar sem ficheiro
    score = carregar_recorde()
    assert score == float('inf')
    print("Teste carregar sem ficheiro: OK")
    
    # Testar salvar e carregar
    salvar_recorde(5)
    score = carregar_recorde()
    assert score == 5
    print("Teste salvar e carregar recorde: OK")
    
    # Testar atualização de recorde
    salvar_recorde(3)
    score = carregar_recorde()
    assert score == 3
    print("Teste atualização de recorde: OK")

if __name__ == "__main__":
    test_score_persistence()
