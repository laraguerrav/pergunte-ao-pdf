"""Interface web: streamlit run app.py"""

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).parent / "src"))
from rag.busca import Indice  # noqa: E402
from rag.documento import dividir, ler_pdf  # noqa: E402
from rag.resposta import responder  # noqa: E402

st.set_page_config(page_title="Pergunte ao PDF", page_icon="📄")
st.title("📄 Pergunte ao PDF")
st.caption("Envie um PDF e faça perguntas. A resposta cita as páginas de onde veio.")

arquivo = st.file_uploader("PDF", type="pdf")
usar_exemplo = st.checkbox("Usar o manual de exemplo (sistema fictício de pedidos)", value=arquivo is None)
fonte = arquivo if arquivo else (Path(__file__).parent / "data" / "manual_exemplo.pdf" if usar_exemplo else None)


@st.cache_resource(show_spinner="Lendo e indexando o PDF...")
def indexar(nome: str, _fonte):
    return Indice(dividir(ler_pdf(_fonte)))


if fonte:
    indice = indexar(getattr(fonte, "name", str(fonte)), fonte)
    st.success(f"{len(indice.trechos)} trechos indexados · busca: {indice.vetorizador.nome}")
    pergunta = st.text_input("Sua pergunta", placeholder="Ex.: o que fazer se o pedido não imprimir?")
    if pergunta:
        with st.spinner("Buscando e respondendo..."):
            r = responder(pergunta, indice)
        st.markdown(r["resposta"])
        for f in r["fontes"]:
            with st.expander(f"Página {f['pagina']} · similaridade {f['similaridade']}"):
                st.write(f["trecho"])
