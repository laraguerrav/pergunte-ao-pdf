import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from rag.busca import Indice, VetorizadorTFIDF  # noqa: E402
from rag.documento import Trecho, dividir, ler_pdf  # noqa: E402
from rag.resposta import montar_prompt, responder  # noqa: E402

PDF = Path(__file__).parents[1] / "data" / "manual_exemplo.pdf"


@pytest.fixture(scope="module")
def indice():
    return Indice(dividir(ler_pdf(PDF)), vetorizador=VetorizadorTFIDF())


def test_le_todas_as_paginas():
    assert len(ler_pdf(PDF)) == 6


def test_divide_com_sobreposicao():
    texto = "palavra " * 300
    trechos = dividir([(1, texto)], tamanho=200, sobreposicao=50)
    assert len(trechos) > 1
    assert all(len(t.texto) <= 200 for t in trechos)


@pytest.mark.parametrize("pergunta,pagina", [
    ("o pedido não imprime na impressora térmica", 4),
    ("como configurar domínio próprio com CNAME", 5),
    ("quando cai o dinheiro do Pix e do cartão", 6),
])
def test_busca_encontra_a_pagina_certa(indice, pergunta, pagina):
    assert indice.buscar(pergunta, k=1)[0][0].pagina == pagina


def test_prompt_inclui_trechos_e_paginas():
    prompt = montar_prompt("pergunta?", [(Trecho("texto X", 3), 0.9)])
    assert "página 3" in prompt and "texto X" in prompt and "APENAS" in prompt


def test_responder_com_modelo_falso(indice):
    falso = NS(messages=NS(create=lambda **_: NS(content=[NS(type="text", text="Use Ctrl + F5 [p. 2]")])))
    r = responder("preço não atualizou", indice, cliente=falso)
    assert r["resposta"].endswith("[p. 2]")
    assert r["fontes"]
