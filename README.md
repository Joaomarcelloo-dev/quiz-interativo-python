# 🇧🇷 Quiz Interativo de História do Brasil

Quiz de linha de comando (CLI) em Python com dois modos de jogo, ranking persistente entre jogadores e integração com uma API externa de perguntas. Projeto de fundamentos focado em **estruturas de dados, funções, persistência em JSON e consumo de API REST**.

## ✨ Funcionalidades

- **Modo História do Brasil**: 20 perguntas de múltipla escolha, em português.
- **Modo Internacional**: 10 perguntas variadas buscadas em tempo real da API [Open Trivia DB](https://opentdb.com/), em inglês.
- **Ranking persistente**: a pontuação de cada jogador é salva em um arquivo `ranking.json` e o placar é exibido ordenado do maior para o menor.
- **Validação de entrada** que se adapta ao número de opções (3 ou 4).
- **Tratamento de erros** de conexão com a API.

## 🛠️ Tecnologias

- **Python 3**
- **[requests](https://pypi.org/project/requests/)** — chamadas HTTP à API
- **json, html, random** — bibliotecas padrão (persistência, decodificação e sorteio)
- **API Open Trivia DB** — fonte das perguntas do modo internacional (gratuita, sem chave)

## ▶️ Como rodar

```bash
# 1. Clone o repositório
git clone https://github.com/Joaomarcelloo-dev/quiz-interativo-python.git
cd quiz-interativo-python

# 2. Crie e ative o ambiente virtual
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute
python quiz.py
```

## 💡 Exemplo de uso

```
========================================
          QUIZ INTERATIVO
========================================

Digite seu nome para começar: João

Escolha o modo de jogo:
1 - História do Brasil (20 perguntas, em português)
2 - Modo Internacional (10 perguntas variadas, em inglês)
Digite 1 ou 2: 1

Pergunta 1 de 20
Quem é considerado o descobridor do Brasil?
A - Dom Pedro II
B - Pedro Álvares Cabral
C - Dom João VI
Escolha a opção certa: b
Parabéns João, você acertou!
```

## 🧠 O que aprendi

- Separar **dados** (lista de dicionários) da **lógica** (funções), substituindo código repetido por um único loop.
- **Persistir dados** entre execuções com leitura e escrita de arquivos JSON.
- Ordenar uma lista de dicionários com `sorted` e `lambda`.
- **Consumir uma API REST** e converter a resposta para o formato interno do programa, tratando decodificação de HTML e embaralhamento de opções.
- Escrever funções **reutilizáveis** que funcionam com diferentes fontes de dados.

---

Projeto 0 (fundamentos) de uma série de estudos em IA aplicada. Desenvolvido por **João Marcello**.
