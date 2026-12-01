from core.models import Commit

# CT-04: Commit válido
arquivos_teste = {"main.py": "print('oi')"}
c1 = Commit(mensagem="feat: init", autor="alex", arquivos=arquivos_teste)
print(c1)
assert len(c1.hash_id) == 8

# CT-07: Imutabilidade
arquivos_teste["main.py"] = "codigo alterado fora"
assert c1.arquivos["main.py"] == "print('oi')"

print("Commit passou nos testes básicos!")