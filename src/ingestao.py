import duckdb
from datetime import datetime
from langchain_community.document_loaders import UnstructuredPDFLoader, PyPDFLoader
from langchain_core.documents import Document
from config import PDF_PATH

def carregar_pdf():
    """Lê o PDF e retorna lista de documentos"""
    print(f"   [ETL] Lendo PDF: {PDF_PATH}...")
    try:
        loader = UnstructuredPDFLoader(PDF_PATH)
        docs = loader.load()
    except Exception:
        print("   [ETL] Aviso: Unstructured falhou, usando PyPDFLoader.")
        loader = PyPDFLoader(PDF_PATH)
        docs = loader.load()
    
    # Enriquecimento
    for doc in docs:
        doc.metadata["source"] = "manual_pdf"
        doc.metadata["ingestion_date"] = str(datetime.now().date())
    
    return docs

def carregar_duckdb():
    """Simula extração de dados estruturados de um ERP/Banco"""
    print("   [ETL] Consultando DuckDB (Produtos)...")
    con = duckdb.connect(database=':memory:')
    
    # CORREÇÃO: Mudamos 'desc' para 'descricao' para evitar erro de SQL
    con.execute("CREATE TABLE produtos (id INTEGER, nome VARCHAR, preco DECIMAL, descricao VARCHAR)")
    
    con.execute("INSERT INTO produtos VALUES (1, 'RAG Enterprise', 5000.00, 'Solução completa de IA.')")
    con.execute("INSERT INTO produtos VALUES (2, 'Consultoria Hora', 300.00, 'Mentoria técnica.')")
    
    rows = con.execute("SELECT * FROM produtos").fetchall()
    
    docs = []
    for row in rows:
        # row[3] agora pega a coluna 'descricao'
        content = f"Produto: {row[1]}\nPreço: R$ {row[2]}\nDescrição: {row[3]}"
        docs.append(Document(
            page_content=content, 
            metadata={"source": "erp_duckdb", "id": row[0]}
        ))
    
    return docs

def executar_pipeline_dados():
    """Função principal que orquestra a ingestão"""
    docs_pdf = carregar_pdf()
    docs_db = carregar_duckdb()
    
    todos_docs = docs_pdf + docs_db
    print(f"   [ETL] Total processado: {len(todos_docs)} documentos.")
    return todos_docs