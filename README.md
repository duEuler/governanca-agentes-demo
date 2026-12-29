# Governança e observabilidade de agentes — demo duEuler

Demonstração sanitizada dos controles que a **duEuler Intelligence** coloca em todo agente em produção: **lista de ferramentas permitidas**, **limite de ações por execução** e **registro estruturado de cada passo** para auditoria e avaliação.

*Sanitized demo of the controls duEuler puts on every production agent: tool allowlist, per-run action limit, and structured logging of every step for audit and evaluation.*

## Rodar · Run

```bash
python3 governanca.py
```

Sem dependências e sem dados reais. A chamada a `apagar_banco` é bloqueada e registrada; nada fora da lista executa, e nenhuma execução passa do limite de ações sem parar e deixar rastro em `trilha.jsonl`.

Contato: https://web.dueuler.com · WhatsApp https://wa.me/5537991007768
