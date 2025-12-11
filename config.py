import os

# Caminhos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "dados")
PDF_PATH = os.path.join(DATA_DIR, "documento.pdf")
CHROMA_PATH = os.path.join(DATA_DIR, "chroma_db_store")

# Configurações de Modelo
MODEL_NAME = "gpt-4o-mini"
EMBEDDING_MODEL = "text-embedding-3-small"

# Configurações de Busca
K_RETRIEVAL = 4         # Quantos docs recuperar
WEIGHT_BM25 = 0.4       # Peso da busca por palavra-chave
WEIGHT_VECTOR = 0.6     # Peso da busca semântica