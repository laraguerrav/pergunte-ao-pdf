"""Leitura do PDF e divisão em pedaços (chunks)."""

from __future__ import annotations

import re
from dataclasses import dataclass

from pypdf import PdfReader


@dataclass
class Trecho:
    texto: str
    pagina: int


def ler_pdf(caminho_ou_arquivo) -> list[tuple[int, str]]:
    """Devolve [(número da página, texto)] ignorando páginas vazias."""
    leitor = PdfReader(caminho_ou_arquivo)
    paginas = []
    for numero, pagina in enumerate(leitor.pages, start=1):
        texto = re.sub(r"\s+", " ", pagina.extract_text() or "").strip()
        if texto:
            paginas.append((numero, texto))
    return paginas


def dividir(paginas: list[tuple[int, str]], tamanho: int = 700, sobreposicao: int = 120) -> list[Trecho]:
    """Quebra cada página em trechos de ~`tamanho` caracteres.

    A sobreposição repete o final de um trecho no começo do próximo,
    para uma ideia que fica na divisa não se perder.
    """
    if sobreposicao >= tamanho:
        raise ValueError("A sobreposição precisa ser menor que o tamanho do trecho.")
    trechos = []
    for numero, texto in paginas:
        inicio = 0
        while inicio < len(texto):
            fim = min(inicio + tamanho, len(texto))
            if fim < len(texto):  # tenta não cortar palavra no meio
                espaco = texto.rfind(" ", inicio, fim)
                if espaco > inicio + tamanho // 2:
                    fim = espaco
            trechos.append(Trecho(texto[inicio:fim].strip(), numero))
            if fim == len(texto):
                break
            inicio = fim - sobreposicao
    return trechos
