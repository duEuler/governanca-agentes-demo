"""Demo sanitizada duEuler: governança e observabilidade de agentes.

Mostra os três controles que colocamos em todo agente em produção:
limite de ações por execução, lista de ferramentas permitidas e registro
estruturado de cada passo para auditoria e avaliação posterior.
"""
import json
from datetime import datetime, timezone


class AgenteGovernado:
    def __init__(self, ferramentas_permitidas, limite_acoes=5, trilha="trilha.jsonl"):
        self.permitidas = set(ferramentas_permitidas)
        self.limite = limite_acoes
        self.trilha = trilha
        self.acoes = 0

    def _registrar(self, evento):
        evento["quando"] = datetime.now(timezone.utc).isoformat()
        with open(self.trilha, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(evento, ensure_ascii=False) + "\n")

    def executar(self, ferramenta, argumentos=None):
        self.acoes += 1
        if ferramenta not in self.permitidas:
            self._registrar({"ferramenta": ferramenta, "resultado": "bloqueada_fora_da_lista"})
            raise PermissionError(f"Ferramenta não permitida: {ferramenta}")
        if self.acoes > self.limite:
            self._registrar({"ferramenta": ferramenta, "resultado": "bloqueada_limite_acoes"})
            raise RuntimeError("Limite de ações por execução atingido")
        self._registrar({"ferramenta": ferramenta, "argumentos": argumentos or {},
                         "resultado": "executada", "acao_numero": self.acoes})
        return f"{ferramenta}: ok"


if __name__ == "__main__":
    agente = AgenteGovernado(["consultar_pedido", "responder_cliente"], limite_acoes=3)
    print(agente.executar("consultar_pedido", {"id": "demo-1"}))
    try:
        agente.executar("apagar_banco")
    except PermissionError as exc:
        print("Bloqueado como esperado:", exc)
