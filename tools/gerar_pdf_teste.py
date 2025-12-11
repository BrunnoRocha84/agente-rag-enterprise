import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# Garante que a pasta dados existe
if not os.path.exists("dados"):
    os.makedirs("dados")

caminho_arquivo = "dados/documento.pdf"

def gerar_pdf():
    c = canvas.Canvas(caminho_arquivo, pagesize=letter)
    width, height = letter

    # Título
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "NEXUS TECH - MANUAL DO COLABORADOR 2025")
    
    c.setFont("Helvetica", 12)
    y_position = height - 80

    texto = [
        "Confidencial - Uso Interno",
        "",
        "1. POLÍTICA DE TRABALHO HÍBRIDO",
        "A partir de Janeiro de 2025, a Nexus Tech adota o modelo '3x2'.",
        "- Dias presenciais obrigatórios: Terças e Quintas-feiras.",
        "- Dias de Home Office: Segundas, Quartas e Sextas.",
        "- Horário núcleo (Core Hours): Todos devem estar online entre 10h e 16h.",
        "",
        "2. BENEFÍCIOS CORPORATIVOS",
        "- Vale Refeição (VR): O valor foi reajustado para R$ 52,00 por dia útil.",
        "- Auxílio Home Office: R$ 150,00 mensais para custeio de internet.",
        "- Plano de Saúde: Bradesco Saúde Top Nacional (Sem coparticipação).",
        "",
        "3. PROJETO SECRETO 'CHIMERA'",
        "O Projeto Chimera refere-se ao desenvolvimento da nova IA Quântica.",
        "- Stack Tecnológica: Python 3.12, Rust e LangChain v0.3.",
        "- Líder do Projeto: Dra. Amanda K. (amanda.k@nexustech.com).",
        "- Data de Lançamento prevista: 15 de Novembro de 2025.",
        "",
        "4. CANAIS DE SUPORTE",
        "- Problemas de TI: Abrir chamado no Jira (SLA de 4 horas).",
        "- RH e Dúvidas de Pagamento: Falar com Roberto Silva no Slack.",
        "- Emergências Prediais: Ligue ramal 9900."
    ]

    for linha in texto:
        c.drawString(50, y_position, linha)
        y_position -= 20 # Espaçamento entre linhas

    c.save()
    print(f"PDF gerado com sucesso em: {caminho_arquivo}")

if __name__ == "__main__":
    gerar_pdf()