import json
import html
import random
import requests

perguntas = [
    {
        "enunciado": "Quem é considerado o descobridor do Brasil?",
        "opcoes": {"a": "Dom Pedro II", "b": "Pedro Álvares Cabral", "c": "Dom João VI"},
        "correta": "b",
    },
    {
        "enunciado": "Em que ano o Brasil foi descoberto?",
        "opcoes": {"a": "1500", "b": "1490", "c": "1600"},
        "correta": "a",
    },
    {
        "enunciado": "Quem foi o primeiro presidente do Brasil?",
        "opcoes": {"a": "Getúlio Vargas", "b": "Deodoro da Fonseca", "c": "Juscelino Kubitschek"},
        "correta": "b",
    },
    {
        "enunciado": "Qual foi o período da Ditadura Militar no Brasil?",
        "opcoes": {"a": "1964 a 1985", "b": "1960 a 1970", "c": "1950 a 1960"},
        "correta": "a",
    },
    {
        "enunciado": "Em que ano ocorreu a Independência do Brasil?",
        "opcoes": {"a": "1822", "b": "1889", "c": "1500"},
        "correta": "a",
    },
    {
        "enunciado": "Qual cidade foi a capital do Brasil antes de Brasília?",
        "opcoes": {"a": "São Paulo", "b": "Salvador", "c": "Rio de Janeiro"},
        "correta": "c",
    },
    {
        "enunciado": "Quem proclamou a Independência do Brasil?",
        "opcoes": {"a": "Dom Pedro I", "b": "Getúlio Vargas", "c": "Marechal Deodoro da Fonseca"},
        "correta": "a",
    },
    {
        "enunciado": "Qual foi a primeira capital do Brasil?",
        "opcoes": {"a": "Rio de Janeiro", "b": "Brasília", "c": "Salvador"},
        "correta": "c",
    },
    {
        "enunciado": "Quem assinou a Lei Áurea?",
        "opcoes": {"a": "Princesa Isabel", "b": "Dom Pedro I", "c": "Getúlio Vargas"},
        "correta": "a",
    },
    {
        "enunciado": "Em que ano a escravidão foi abolida no Brasil?",
        "opcoes": {"a": "1822", "b": "1888", "c": "1889"},
        "correta": "b",
    },
    {
        "enunciado": "Qual foi o último imperador do Brasil?",
        "opcoes": {"a": "Dom Pedro I", "b": "Dom Pedro II", "c": "Dom João VI"},
        "correta": "b",
    },
    {
        "enunciado": "Qual foi o principal produto exportado do Brasil durante o período colonial?",
        "opcoes": {"a": "Açúcar", "b": "Ouro", "c": "Pau-brasil"},
        "correta": "c",
    },
    {
        "enunciado": "Qual presidente ficou conhecido como 'Pai dos Pobres'?",
        "opcoes": {"a": "Getúlio Vargas", "b": "Juscelino Kubitschek", "c": "Jânio Quadros"},
        "correta": "a",
    },
    {
        "enunciado": "Qual presidente foi responsável pela construção de Brasília?",
        "opcoes": {"a": "Getúlio Vargas", "b": "Juscelino Kubitschek", "c": "Jânio Quadros"},
        "correta": "b",
    },
    {
        "enunciado": "Em que ano Brasília foi inaugurada?",
        "opcoes": {"a": "1960", "b": "1950", "c": "1970"},
        "correta": "a",
    },
    {
        "enunciado": "Qual oceano banha o litoral brasileiro?",
        "opcoes": {"a": "Pacífico", "b": "Índico", "c": "Atlântico"},
        "correta": "c",
    },
    {
        "enunciado": "Qual é a capital do Brasil?",
        "opcoes": {"a": "Rio de Janeiro", "b": "Brasília", "c": "Salvador"},
        "correta": "b",
    },
    {
        "enunciado": "Qual é o maior bioma do Brasil?",
        "opcoes": {"a": "Cerrado", "b": "Caatinga", "c": "Amazônia"},
        "correta": "c",
    },
    {
        "enunciado": "Qual estado brasileiro tem a maior população?",
        "opcoes": {"a": "Minas Gerais", "b": "São Paulo", "c": "Rio de Janeiro"},
        "correta": "b",
    },
    {
        "enunciado": "Em que ano foi proclamada a República do Brasil?",
        "opcoes": {"a": "1822", "b": "1888", "c": "1889"},
        "correta": "c",
    },
]


def jogar(nome, perguntas):
    pontos = 0
    total = len(perguntas)

    for indice, pergunta in enumerate(perguntas, start=1):
        print(f'\nPergunta {indice} de {total}')
        print(pergunta['enunciado'])

        for letra, texto in pergunta['opcoes'].items():
            print(f'{letra.upper()} - {texto}')

        letras_validas = list(pergunta['opcoes'].keys())

        while True:
            resposta = input('Escolha a opção certa: ').lower().strip()
            if resposta not in letras_validas:
                opcoes_texto = ', '.join(letra.upper() for letra in letras_validas)
                print(f'Opção inválida. Escolha apenas {opcoes_texto}.')
            else:
                break

        if resposta == pergunta['correta']:
            print(f'Parabéns {nome}, você acertou!')
            pontos += 1
        else:
            letra_certa = pergunta['correta']
            print(f"Você errou! A resposta certa é {letra_certa.upper()} - {pergunta['opcoes'][letra_certa]}")

    return pontos


def salvar_pontuacao(nome, pontos):
    try:
        with open('ranking.json', 'r', encoding='utf-8') as arquivo:
            ranking = json.load(arquivo)
    except FileNotFoundError:
        ranking = []

    ranking.append({'nome': nome, 'pontos': pontos})

    with open('ranking.json', 'w', encoding='utf-8') as arquivo:
        json.dump(ranking, arquivo, ensure_ascii=False, indent=4)


def mostrar_ranking():
    try:
        with open('ranking.json', 'r', encoding='utf-8') as arquivo:
            ranking = json.load(arquivo)
    except FileNotFoundError:
        print('Ainda não há pontuações registradas.')
        return

    ranking_ordenado = sorted(ranking, key=lambda jogador: jogador['pontos'], reverse=True)

    print('\n' + '=' * 30)
    print('           RANKING')
    print('=' * 30)
    for posicao, jogador in enumerate(ranking_ordenado, start=1):
        print(f"{posicao}º - {jogador['nome']}: {jogador['pontos']} pontos")


def buscar_perguntas_api(quantidade=10):
    url = f'https://opentdb.com/api.php?amount={quantidade}&type=multiple'
    resposta = requests.get(url, timeout=10)
    dados = resposta.json()

    perguntas_convertidas = []
    for item in dados['results']:
        enunciado = html.unescape(item['question'])
        correta_texto = html.unescape(item['correct_answer'])
        erradas = [html.unescape(e) for e in item['incorrect_answers']]

        todas_opcoes = erradas + [correta_texto]
        random.shuffle(todas_opcoes)

        opcoes = {}
        correta_letra = None
        for letra, texto in zip(['a', 'b', 'c', 'd'], todas_opcoes):
            opcoes[letra] = texto
            if texto == correta_texto:
                correta_letra = letra

        perguntas_convertidas.append({
            'enunciado': enunciado,
            'opcoes': opcoes,
            'correta': correta_letra,
        })

    return perguntas_convertidas


def main():
    print('=' * 40)
    print('          QUIZ INTERATIVO')
    print('=' * 40)
    nome = input('\nDigite seu nome para começar: ').strip()

    print('\nEscolha o modo de jogo:')
    print('1 - História do Brasil (20 perguntas, em português)')
    print('2 - Modo Internacional (10 perguntas variadas, em inglês)')

    while True:
        modo = input('Digite 1 ou 2: ').strip()
        if modo in ['1', '2']:
            break
        print('Opção inválida. Digite 1 ou 2.')

    if modo == '1':
        perguntas_do_jogo = perguntas
    else:
        print('\nBuscando perguntas na internet...')
        try:
            perguntas_do_jogo = buscar_perguntas_api(10)
        except requests.exceptions.RequestException:
            print('Erro de conexão. Vamos jogar com as perguntas do Brasil.')
            perguntas_do_jogo = perguntas

    pontos = jogar(nome, perguntas_do_jogo)

    salvar_pontuacao(nome, pontos)
    print(f'\n{nome}, você fez {pontos} de {len(perguntas_do_jogo)} pontos!')

    mostrar_ranking()

main()