"""Geração da resposta: o modelo só pode usar os trechos encontrados."""

from __future__ import annotations

import os

from .busca import Indice
from .documento import Trecho

MODELO = os.getenv("MODELO", "claude-sonnet-5-5")

INSTRUCOES = """Responda à pergunta usando APENAS os trechos do documento abaixo.
- Cite a página de onde tirou cada informação, assim: [p. 3].
- Se a resposta não estiver nos trechos, diga claramente que o documento não traz essa informação. Não use conhecimento de fora.
- Responda em português, de forma curta e direta."""


def montar_prompt(pergunta: str, encontrados: list[tuple[Trecho, float]]) -> str:
    contexto = "\n\n".join(f"[Trecho {i} | página {t.pagina}]\n{t.texto}" for i, (t, _) in enumerate(encontrados, 1))
    return f"{INSTRUCOES}\n\n<documento>\n{contexto}\n</documento>\n\nPergunta: {pergunta}"


def responder(pergunta: str, indice: Indice, cliente=None, k: int = 4) -> dict:
    encontrados = indice.buscar(pergunta, k=k)
    if not encontrados:
        return {"resposta": "Não encontrei nada sobre isso no documento.", "fontes": []}
    if cliente is None:
        import anthropic

        cliente = anthropic.Anthropic()
    msg = cliente.messages.create(
        model=MODELO, max_tokens=800, messages=[{"role": "user", "content": montar_prompt(pergunta, encontrados)}]
    )
    texto = "".join(b.text for b in msg.content if b.type == "text")
    fontes = [{"pagina": t.pagina, "trecho": t.texto, "similaridade": round(nota, 3)} for t, nota in encontrados]
    return {"resposta": texto, "fontes": fontes}
