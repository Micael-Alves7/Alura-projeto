from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os
import glob

# Cria a instância da aplicação FastAPI
app = FastAPI()

# Configuração do Middleware CORS para aceitar requisições de qualquer origem
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Definição dos caminhos absolutos para a pasta de imagens
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")

# Lista com as 30 figurinhas.
# Apenas as figurinhas cujas imagens existem na pasta figurinhas/ estão ativas (ids 1 e 2).
# As demais (ids 3 a 30) estão comentadas porque não estão disponíveis ainda.
figurinhas = [
    {
        "id": 1,
        "nome": "Alan Turing",
        "categoria": "IA",
        "imagem_url": "/figurinhas/1/imagem"
    },
    {
        "id": 2,
        "nome": "John McCarthy",
        "categoria": "IA",
        "imagem_url": "/figurinhas/2/imagem"
    },
    # {
    #     "id": 3,
    #     "nome": "Ada Lovelace",
    #     "categoria": "Programação",
    #     "imagem_url": "/figurinhas/3/imagem"
    # },
    # {
    #     "id": 4,
    #     "nome": "Grace Hopper",
    #     "categoria": "Programação",
    #     "imagem_url": "/figurinhas/4/imagem"
    # },
    # {
    #     "id": 5,
    #     "nome": "Dennis Ritchie",
    #     "categoria": "Sistemas",
    #     "imagem_url": "/figurinhas/5/imagem"
    # },
    # {
    #     "id": 6,
    #     "nome": "Ken Thompson",
    #     "categoria": "Sistemas",
    #     "imagem_url": "/figurinhas/6/imagem"
    # },
    # {
    #     "id": 7,
    #     "nome": "Linus Torvalds",
    #     "categoria": "Sistemas",
    #     "imagem_url": "/figurinhas/7/imagem"
    # },
    # {
    #     "id": 8,
    #     "nome": "Tim Berners-Lee",
    #     "categoria": "Web",
    #     "imagem_url": "/figurinhas/8/imagem"
    # },
    # {
    #     "id": 9,
    #     "nome": "Margaret Hamilton",
    #     "categoria": "Engenharia de Software",
    #     "imagem_url": "/figurinhas/9/imagem"
    # },
    # {
    #     "id": 10,
    #     "nome": "Claude Shannon",
    #     "categoria": "Teoria da Informação",
    #     "imagem_url": "/figurinhas/10/imagem"
    # },
    # {
    #     "id": 11,
    #     "nome": "Donald Knuth",
    #     "categoria": "Algoritmos",
    #     "imagem_url": "/figurinhas/11/imagem"
    # },
    # {
    #     "id": 12,
    #     "nome": "Richard Hamming",
    #     "categoria": "Teoria da Informação",
    #     "imagem_url": "/figurinhas/12/imagem"
    # },
    # {
    #     "id": 13,
    #     "nome": "Guido van Rossum",
    #     "categoria": "Programação",
    #     "imagem_url": "/figurinhas/13/imagem"
    # },
    # {
    #     "id": 14,
    #     "nome": "James Gosling",
    #     "categoria": "Programação",
    #     "imagem_url": "/figurinhas/14/imagem"
    # },
    # {
    #     "id": 15,
    #     "nome": "Bjarne Stroustrup",
    #     "categoria": "Programação",
    #     "imagem_url": "/figurinhas/15/imagem"
    # },
    # {
    #     "id": 16,
    #     "nome": "Yukihiro Matsumoto",
    #     "categoria": "Programação",
    #     "imagem_url": "/figurinhas/16/imagem"
    # },
    # {
    #     "id": 17,
    #     "nome": "Brendan Eich",
    #     "categoria": "Web",
    #     "imagem_url": "/figurinhas/17/imagem"
    # },
    # {
    #     "id": 18,
    #     "nome": "Barbara Liskov",
    #     "categoria": "Programação",
    #     "imagem_url": "/figurinhas/18/imagem"
    # },
    # {
    #     "id": 19,
    #     "nome": "Edsger Dijkstra",
    #     "categoria": "Algoritmos",
    #     "imagem_url": "/figurinhas/19/imagem"
    # },
    # {
    #     "id": 20,
    #     "nome": "Leslie Lamport",
    #     "categoria": "Sistemas Distribuídos",
    #     "imagem_url": "/figurinhas/20/imagem"
    # },
    # {
    #     "id": 21,
    #     "nome": "Andrew Tanenbaum",
    #     "categoria": "Sistemas",
    #     "imagem_url": "/figurinhas/21/imagem"
    # },
    # {
    #     "id": 22,
    #     "nome": "Steve Wozniak",
    #     "categoria": "Hardware",
    #     "imagem_url": "/figurinhas/22/imagem"
    # },
    # {
    #     "id": 23,
    #     "nome": "Richard Stallman",
    #     "categoria": "Software Livre",
    #     "imagem_url": "/figurinhas/23/imagem"
    # },
    # {
    #     "id": 24,
    #     "nome": "Vint Cerf",
    #     "categoria": "Redes",
    #     "imagem_url": "/figurinhas/24/imagem"
    # },
    # {
    #     "id": 25,
    #     "nome": "Bob Kahn",
    #     "categoria": "Redes",
    #     "imagem_url": "/figurinhas/25/imagem"
    # },
    # {
    #     "id": 26,
    #     "nome": "Marc Andreessen",
    #     "categoria": "Web",
    #     "imagem_url": "/figurinhas/26/imagem"
    # },
    # {
    #     "id": 27,
    #     "nome": "John von Neumann",
    #     "categoria": "Arquitetura",
    #     "imagem_url": "/figurinhas/27/imagem"
    # },
    # {
    #     "id": 28,
    #     "nome": "Konrad Zuse",
    #     "categoria": "Hardware",
    #     "imagem_url": "/figurinhas/28/imagem"
    # },
    # {
    #     "id": 29,
    #     "nome": "Charles Babbage",
    #     "categoria": "Hardware",
    #     "imagem_url": "/figurinhas/29/imagem"
    # },
    # {
    #     "id": 30,
    #     "nome": "Marvin Minsky",
    #     "categoria": "IA",
    #     "imagem_url": "/figurinhas/30/imagem"
    # }
]

# Endpoint GET "/figurinhas" que retorna a lista de figurinhas ativas
@app.get("/figurinhas")
def listar_figurinhas():
    return figurinhas

# Endpoint GET "/figurinhas/{id}/imagem"
@app.get("/figurinhas/{id}/imagem")
def obter_imagem_figurinha(id: int):
    # Constrói o padrão glob para buscar arquivos na pasta figurinhas/
    # O padrão f"{id:02d}[!0-9]*" garante que o id corresponda a dois dígitos (ex: 01, 02) 
    # e não seja seguido imediatamente por outro dígito (ex: para evitar que "1" bata com "10" ou "11").
    padrao = os.path.join(PASTA_IMAGENS, f"{id:02d}[!0-9]*")
    arquivos = glob.glob(padrao)
    
    if not arquivos:
        raise HTTPException(status_code=404, detail="Imagem não encontrada")
    
    # Retorna o arquivo encontrado
    return FileResponse(arquivos[0])
