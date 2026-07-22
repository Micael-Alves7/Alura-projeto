# 🏆 Alura Album - Copa do Mundo Tech

O **Alura Album** é uma aplicação web interativa que funciona como um álbum de figurinhas virtual, celebrando as mentes mais brilhantes e pioneiras no universo da tecnologia e do desenvolvimento de software. Dividido em seções temáticas, o álbum homenageia figuras históricas e contemporâneas em áreas como Inteligência Artificial, Python, Banco de Dados, Sistemas Operacionais e grandes nomes da comunidade de tecnologia no Brasil.

---

## 🎯 Objetivo do Projeto

O objetivo principal deste projeto é proporcionar uma experiência nostálgica e altamente interativa de colecionar figurinhas, utilizando tecnologias web modernas. Ele simula de forma realista o manuseio de um álbum físico (folheamento de páginas com sombras e efeitos sonoros tridimensionais), enquanto se conecta de forma dinâmica a uma API backend para carregar e colar as figurinhas coletadas.

---

## 🛠️ Tecnologias Utilizadas

- **HTML5**: Estruturação semântica das páginas e slots de figurinhas.
- **CSS3 (Vanilla)**: Design visual moderno com tema escuro (cyberpunk/neon), animações personalizadas (glitch, elementos flutuantes) e sombras realistas para simulação 3D.
- **JavaScript (Vanilla)**: Lógica de controle de estados, integração com API e manipulação de eventos de mouse/touch.
- **Biblioteca [St.PageFlip](https://nodeca.github.io/page-flip/)**: Biblioteca JS para simulação de folheamento de páginas com física realista.
- **Web Audio API**: Sintetização de efeitos sonoros em tempo real (efeito de papel virando).

---

## 📁 Funcionalidades dos Arquivos Envolvidos

O projeto é composto por três arquivos principais estruturados de forma modular:

### 1. 📄 [index.html](file:///c:/Users/Usuário/Downloads/i-arq-ia-alura-album-main/i-arq-ia-alura-album-main/index.html)
Responsável por estruturar todo o conteúdo e layout do álbum.
- **Estrutura de Páginas**: Define a capa (**Página 0**), as páginas internas de conteúdo (**Páginas 1 a 6**) organizadas por categorias, e a contracapa (**Página 7**).
- **Categorias do Álbum**:
  - **Página 1 (IA)**: Pioneiros da Inteligência Artificial (ex: Alan Turing, Sam Altman, Geoffrey Hinton).
  - **Página 2 (Python)**: Arquitetos da Simplicidade (ex: Guido van Rossum, Tim Peters, Wes McKinney).
  - **Página 3 (Banco de Dados)**: Arquitetos de Bancos de Dados (ex: Edgar F. Codd, Larry Ellison, Salvatore Sanfilippo).
  - **Página 4 (Sistemas Operacionais)**: Criadores de sistemas fundamentais (ex: Linus Torvalds, Dennis Ritchie, Bill Gates, Steve Jobs).
  - **Páginas 5 e 6 (Brasil)**: Grandes educadores e celebridades da tecnologia nacional (ex: Paulo Silveira, Gustavo Guanabara, Rafaela Ballerini e um slot especial "Você" na figurinha #30).
- **Controles de Interface**: Inclui botões para ligar/desligar o som e setas de navegação (Anterior/Próximo).
- **Scripts Externos**: Carrega a biblioteca `page-flip.browser.min.js` a partir de uma CDN antes do arquivo de lógica local.

### 2. 🎨 [style.css](file:///c:/Users/Usuário/Downloads/i-arq-ia-alura-album-main/i-arq-ia-alura-album-main/style.css)
Responsável por toda a identidade visual premium, transições e efeitos estéticos.
- **Identidade Visual (Temas)**: Utiliza variáveis de CSS (`:root`) para gerenciar uma paleta moderna baseada em tons de azul escuro espacial, preto e detalhes em azul elétrico/neon.
- **Efeitos Especiais de Animação**:
  - **Efeito Glitch**: Aplicado ao título da capa ("ALURA ALBUM") simulando distorções cibernéticas digitais.
  - **Cards Flutuantes e Esfera 3D**: Mini-cards de silhueta orbitando uma esfera central com efeitos de pulsação e rotação em múltiplos eixos.
  - **Efeito de Lombada (Crease)**: Adiciona gradientes de sombras sutis nas laterais internas de cada página para simular a curvatura do livro aberto.
- **Grid dos Slots**: Estiliza os slots vazios com bordas tracejadas e números destacados. Quando uma figurinha é carregada, o CSS remove o texto de fundo e insere a foto como preenchimento total com um gradiente suave contendo o nome da pessoa na base.
- **Responsividade e Estados**: Suporte para cursores interativos (`grab` / `grabbing`) e transições fluidas no hover de elementos interativos.

### 3. ⚡ [app.js](file:///c:/Users/Usuário/Downloads/i-arq-ia-alura-album-main/i-arq-ia-alura-album-main/app.js)
Responsável por dar vida ao projeto através de comportamentos dinâmicos e conexão com o backend.
- **Integração com API Backend**:
  - Tenta buscar as figurinhas cadastradas no backend executando em `http://localhost:8000/figurinhas`.
  - Associa cada ID de figurinha ao slot correspondente no HTML.
  - Insere a tag `<img>` dinamicamente com animação de fade/escala simulando a colagem física da figurinha.
  - Em caso de indisponibilidade da API, exibe avisos informativos no console sem quebrar a renderização inicial do álbum.
- **Configuração do PageFlip**:
  - Inicializa o livro tridimensional com restrições e customizações específicas (tamanho ideal de página, animações mais ágeis de 800ms).
  - Implementa um algoritmo customizado de arraste (drag threshold de 10px) para diferenciar cliques estáticos de intenções de arraste, tornando o folheamento por mouse ou touch em dispositivos móveis muito mais suave e natural.
- **Efeitos de Áudio Sintetizados**:
  - Utiliza a **Web Audio API** para gerar dinamicamente o som de papel virando.
  - O som é composto por ruído branco (White Noise) moldado por um envelope de ganho rápido no início e decaimento suave.
  - Aplica um filtro passa-banda (Bandpass Filter) com varredura de frequência decrescente (1500Hz para 350Hz) para recriar o deslocamento de ar ("whoosh") característico do papel, seguido por um filtro passa-baixa (Lowpass Filter) para remover agudos indesejados.

---

## 🚀 Como Executar o Projeto

### Passo 1: Iniciar o Backend (FastAPI)
Para que as figurinhas apareçam coladas no álbum, é necessário executar o servidor da API. 
1. Abra o terminal na raiz do projeto.
2. Navegue até a pasta do backend (exemplo):
   ```bash
   cd backend/dia-3
   ```
3. Inicie o servidor Uvicorn:
   ```bash
   uvicorn main:app --reload
   ```
   *O backend estará rodando no endereço `http://localhost:8000`.*

### Passo 2: Executar o Frontend
Com o backend ativo, você pode carregar a interface visual:
- **Opção 1**: Abra diretamente o arquivo `index.html` em qualquer navegador.
- **Opção 2**: Use extensões como o **Live Server** (do VS Code) para hospedar a aplicação estática localmente.

---

*Desenvolvido durante a Imersão Alura de Julho de 2026.*
