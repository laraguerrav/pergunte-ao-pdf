"""Busca vetorial: transforma textos em vetores e acha os trechos mais parecidos com a pergunta."""

from __future__ import annotations

import numpy as np

from .documento import Trecho


class VetorizadorTFIDF:
    """Vetores TF-IDF (scikit-learn). Leve, roda em qualquer lugar e não baixa nada."""

    nome = "TF-IDF"

    def __init__(self):
        from sklearn.feature_extraction.text import TfidfVectorizer

        self.modelo = TfidfVectorizer(strip_accents="unicode", lowercase=True, ngram_range=(1, 2))

    def ajustar(self, textos: list[str]) -> np.ndarray:
        return self.modelo.fit_transform(textos).toarray()

    def transformar(self, textos: list[str]) -> np.ndarray:
        return self.modelo.transform(textos).toarray()


class VetorizadorEmbeddings:
    """Embeddings semânticos (sentence-transformers): entende sinônimos, não só palavras iguais."""

    nome = "Embeddings (MiniLM multilíngue)"

    def __init__(self, modelo: str = "paraphrase-multilingual-MiniLM-L12-v2"):
        from sentence_transformers import SentenceTransformer

        self.modelo = SentenceTransformer(modelo)

    def ajustar(self, textos: list[str]) -> np.ndarray:
        return self.transformar(textos)

    def transformar(self, textos: list[str]) -> np.ndarray:
        return self.modelo.encode(textos, normalize_embeddings=True)


def criar_vetorizador(preferir_embeddings: bool = True):
    if preferir_embeddings:
        try:
            return VetorizadorEmbeddings()
        except Exception:  # biblioteca não instalada ou sem internet para baixar o modelo
            pass
    return VetorizadorTFIDF()


class Indice:
    def __init__(self, trechos: list[Trecho], vetorizador=None):
        if not trechos:
            raise ValueError("O documento não tem texto para indexar.")
        self.trechos = trechos
        self.vetorizador = vetorizador or criar_vetorizador()
        self.matriz = self._normalizar(self.vetorizador.ajustar([t.texto for t in trechos]))

    @staticmethod
    def _normalizar(m: np.ndarray) -> np.ndarray:
        normas = np.linalg.norm(m, axis=1, keepdims=True)
        return m / np.where(normas == 0, 1, normas)

    def buscar(self, pergunta: str, k: int = 4) -> list[tuple[Trecho, float]]:
        """Similaridade de cosseno entre a pergunta e cada trecho; devolve os k melhores."""
        q = self._normalizar(self.vetorizador.transformar([pergunta]))[0]
        notas = self.matriz @ q
        melhores = np.argsort(-notas)[:k]
        return [(self.trechos[i], float(notas[i])) for i in melhores if notas[i] > 0]
