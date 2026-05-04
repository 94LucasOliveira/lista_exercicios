import json
import os
import escola

def test_logic():
    # Resetar lista global para teste
    escola.alunos = []
    
    # Simular adição de alunos
    escola.alunos.append({"nome": "Alice", "nota": 8.5})
    escola.alunos.append({"nome": "Bob", "nota": 6.0})
    escola.alunos.append({"nome": "Charlie", "nota": 7.0})
    
    # Testar exportação
    escola.exportar_dados()
    assert os.path.exists("turma.json"), "Erro: Ficheiro turma.json não criado"
    
    with open("turma.json", "r") as f:
        dados = json.load(f)
        assert len(dados) == 3
        assert dados[0]["nome"] == "Alice"
    print("Teste de exportação JSON: OK")
    
    # Testar lógica de filtragem (visual manual via output ou mock)
    print("\nValidando filtragem manual:")
    escola.listar_aprovados() # Esperado: Alice e Charlie
    escola.listar_reprovados() # Esperado: Bob

if __name__ == "__main__":
    test_logic()
