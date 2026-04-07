p1 = 0
pc = 0
subs = 0
porrete = 0

print('Você está em um laboratório abandonado.')

p = int(input('Qual porta você vai, 1 ou 2? '))

if p == 2:
    print('Você encontrou um quarto da bagunça')
    print('Parece que tem um tipo de gosma. Que nojo!')

    continuar = input('Quer continuar explorando ou voltar? ').strip().upper()

    if continuar == 'CONTINUAR':
        p1 += 1
    else:
        print('Vai continuar sim, vacilão!')
        pc += 1

if p == 1 or pc == 1:

    esc1 = input('Opa, aqui tem um PC e uma lanterna. Qual você vai escolher? ').strip().upper()

    if esc1 == 'PC':

        print('Olha, tem uma mensagem! Vamos ler.')
        print('Registro do Laboratório – Dr. Henrique')
        print('Se alguém encontrou esta mensagem, significa que o experimento falhou.')
        print('O Projeto Ômega saiu do controle.')
        print('O monstro está vivo.')

    else:
        print('Com essa lanterna dá pra enxergar tudo!')
        print('Olha! Uma carta.')
        print('Registro do Laboratório – Dr. Henrique')
        print('O experimento falhou.')
        print('O monstro está vivo.')

    esc2 = input('Fugir ou enfrentar o monstro? ').strip().upper()

    if esc2 == 'FUGIR':

        print('Você é um cagão!')
        print('GAME OVER')

    else:

        print('Você é corajoso!')
        print('Vamos investigar.')

        print('Aviso urgente – Dr. Henrique')
        print('A criatura não pode ser morta com armas comuns.')
        print('A única forma é com a substância experimental.')

        print('Que coincidência! Você encontrou a substância.')

        esc3 = input('Pegar a substância ou não? ').strip().upper()

        if esc3 == 'PEGAR':
            subs = 1
        else:
            print('Você é idiota? Pegue!')
            subs = 1

        if subs == 1:

            print('Você achou um porrete!')

            esc4 = input('Pegar o porrete ou não? ').strip().upper()

            if esc4 == 'PEGAR':
                porrete = 1
            else:
                print('Você se garante na mão? PEGUE!')
                porrete = 1

            print('MEU DEUS! OLHA O BICHÃO!')

            esc5 = input('Temos o porrete e a substância. Qual jogar? ').strip().upper()

            if esc5 == 'PORRETE':

                print('Qual o seu problema? O cientista avisou!')
                print('Você morreu!')
                print('GAME OVER')

            else:

                print('Boa! Você seguiu o que o cientista falou!')
                print('O bicho morreu!')

                print('Olha ali a saída!')
                print('*Você caminha até a porta...*')
                print('*O teto desaba e você morre.*')

                print('Você chegou ao final do JOGO (perdeu kkkkk)')
                print('Créditos: Ryan Passos')
                print('Parte 1 em : 01/04/2026')