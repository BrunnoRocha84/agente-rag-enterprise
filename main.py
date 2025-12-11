import os
import sys
from dotenv import load_dotenv

# Importações dos nossos módulos
from src.ingestao import executar_pipeline_dados
from src.rag_engine import preparar_retrievers, criar_chain

# Carrega variáveis de ambiente (.env)
load_dotenv()

def main():
    print("=== INICIANDO SISTEMA RAG ENTERPRISE ===")
    
    # Passo 1: Ingestão de Dados
    # Em produção, isso poderia ser um job separado que roda à noite
    dados_brutos = executar_pipeline_dados()
    
    # Passo 2: Preparação da IA (Indexação)
    retriever_hibrido = preparar_retrievers(dados_brutos)
    
    # Passo 3: Criação do Agente
    agente_chain = criar_chain(retriever_hibrido)
    
    print("\nSistema Pronto! (Digite 'sair' para encerrar)")
    print("-" * 50)
    
    while True:
        try:
            pergunta = input("\nUsuario: ")
            if pergunta.lower() in ["sair", "exit", "fui"]:
                print("Encerrando...")
                break
            
            # Executa o agente
            print("Agente pensando...")
            resposta = agente_chain.invoke({"question": pergunta})
            
            print(f"Agente: {resposta['answer']}")
            
            # Debug: Mostrar se a info veio do PDF ou DuckDB
            # fontes = set([doc.metadata.get('source') for doc in resposta['source_documents']])
            # print(f"[Debug - Fontes: {fontes}]")
            
        except KeyboardInterrupt:
            print("\nOperação interrompida.")
            break
        except Exception as e:
            print(f"Erro: {e}")

if __name__ == "__main__":
    main()