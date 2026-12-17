"""Gera data/manual_exemplo.pdf: manual de um sistema de pedidos FICTÍCIO (PedeFácil), usado para testar o RAG."""

from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer

PAGINAS = [
    ("Manual do PedeFácil – Introdução",
     "O PedeFácil é um sistema fictício de cardápio digital e gestão de pedidos para restaurantes. "
     "O cliente final acessa o cardápio por um link ou QR Code, escolhe os itens e paga online. "
     "O restaurante acompanha os pedidos no Painel, que funciona no navegador. Suporte: segunda a sábado, das 9h às 22h, pelo chat do Painel."),
    ("Cadastro de produtos",
     "Para cadastrar um produto, acesse Painel > Cardápio > Novo produto. Informe nome, descrição, preço, categoria e foto. "
     "A foto deve ter no máximo 2 MB, nos formatos JPG ou PNG. Adicionais, como bacon extra, são cadastrados em Grupos de complementos. "
     "Para pausar um produto sem apagá-lo, desligue a chave Disponível. Alterações de preço aparecem para o cliente em até 1 minuto; "
     "se não aparecerem, peça para atualizar a página com Ctrl + F5."),
    ("Horários e área de entrega",
     "O horário de funcionamento fica em Painel > Configurações > Horários. Fora desse horário, a loja aparece como Fechada e não recebe pedidos. "
     "A área de entrega é definida por raio em quilômetros ou por bairros, cada um com sua taxa. O pedido mínimo padrão é R$ 20,00 e pode ser alterado."),
    ("Impressão de pedidos",
     "O PedeFácil imprime em impressoras térmicas de 58 mm ou 80 mm, por USB ou pela rede. Instale o aplicativo PedeFácil Print no computador do caixa "
     "e selecione a impressora em Configurações > Impressão. Se o pedido não imprimir: 1) confira papel, energia e cabo; 2) verifique se o PedeFácil Print está aberto; "
     "3) em impressoras de rede, confirme se o IP mudou e fixe o IP no roteador; 4) imprima uma página de teste. "
     "Se nada resolver, abra um chamado informando o modelo da impressora e o horário do último pedido impresso."),
    ("Domínio próprio",
     "Para usar um domínio próprio, como pedidos.seurestaurante.com.br, crie um registro CNAME apontando para lojas.pedefacil.app no painel onde o domínio foi comprado. "
     "Depois, informe o domínio em Configurações > Domínio. A propagação do DNS pode levar até 48 horas. O certificado de segurança (HTTPS) é emitido automaticamente."),
    ("Pagamentos e planos",
     "O pagamento online aceita Pix e cartão de crédito. O valor das vendas com cartão cai na conta do restaurante em 30 dias; o Pix cai na hora. "
     "Existem três planos: Essencial (cardápio digital), Delivery (cardápio + gestão de entregas) e Completo (inclui integrações e relatórios). "
     "A troca de plano pode ser feita a qualquer momento pelo Painel > Assinatura e vale a partir do próximo ciclo."),
]


def main():
    destino = Path(__file__).resolve().parents[1] / "data" / "manual_exemplo.pdf"
    estilos = getSampleStyleSheet()
    partes = []
    for i, (titulo, texto) in enumerate(PAGINAS):
        partes += [Paragraph(titulo, estilos["Heading1"]), Spacer(1, 12), Paragraph(texto, estilos["BodyText"])]
        if i < len(PAGINAS) - 1:
            partes.append(PageBreak())
    SimpleDocTemplate(str(destino), pagesize=A4, title="Manual do PedeFácil (fictício)").build(partes)
    print(f"Gerado: {destino}")


if __name__ == "__main__":
    main()
