from datetime import datetime, timezone
import hashlib
import json

class Commit:
    def __init__(self, mensagem: str, autor: str, arquivos: dict[str, str]):

        if not mensagem.strip():
            raise ValueError("A mensagem não pode ser vazia")
        if not autor.strip():
            raise ValueError("O commit precisa de um autor")
        if not len(arquivos):
            raise ValueError("Selecione um arquivo")
        
        self.mensagem: str = mensagem.strip()
        self.autor: str = autor.strip()
        self.arquivos: dict[str, str] = arquivos.copy()
        self.criado_em: datetime = datetime.now(timezone.utc)
        self.hash_id: str = self._gerar_hash()

    def _gerar_hash(self) -> str:
        pacote = {
            "mensagem": self.mensagem, 
            "autor": self.autor, 
            "arquivos": self.arquivos,
            "criado_em": self.criado_em.isoformat()

        }
        texto_json = json.dumps(pacote, sort_keys=True)
        dados_bytes = texto_json.encode("utf-8")
        hash_curto = hashlib.sha256(dados_bytes).hexdigest()[:8]
        return hash_curto

    def __repr__(self) -> str:
        return f"Commit(mensagem={self.mensagem!r}, autor={self.autor!r}, hash_id={self.hash_id!r})"
