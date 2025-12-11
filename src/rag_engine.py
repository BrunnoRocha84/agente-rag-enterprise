from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_community.retrievers import BM25Retriever
from langchain.retrievers import EnsembleRetriever
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain

import config

def preparar_retrievers(docs):
    """Cria os índices BM25 e ChromaDB e retorna o Ensemble"""
    
    # 1. Chunking
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    splits = splitter.split_documents(docs)
    
    # 2. Vector Store (Chroma)
    print("   [RAG] Atualizando Banco Vetorial (ChromaDB)...")
    embeddings = OpenAIEmbeddings(model=config.EMBEDDING_MODEL)
    
    # Em produção real, você verificaria se o banco já existe antes de recriar
    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=embeddings,
        collection_name="enterprise_rag",
        persist_directory=config.CHROMA_PATH
    )
    retriever_vec = vectorstore.as_retriever(search_kwargs={"k": config.K_RETRIEVAL})
    
    # 3. Keyword Search (BM25) - Ótimo para termos exatos
    print("   [RAG] Criando índice BM25...")
    retriever_bm25 = BM25Retriever.from_documents(splits)
    retriever_bm25.k = config.K_RETRIEVAL
    
    # 4. Híbrido
    ensemble = EnsembleRetriever(
        retrievers=[retriever_bm25, retriever_vec],
        weights=[config.WEIGHT_BM25, config.WEIGHT_VECTOR]
    )
    
    return ensemble

def criar_chain(ensemble_retriever):
    """Monta o cérebro do agente com memória"""
    llm = ChatOpenAI(model=config.MODEL_NAME, temperature=0)
    
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer"
    )
    
    chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=ensemble_retriever,
        memory=memory,
        return_source_documents=True,
        verbose=False
    )
    
    return chain