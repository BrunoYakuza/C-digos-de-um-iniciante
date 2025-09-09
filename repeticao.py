filmes = int(input('Filmes de 1 a 5 para avaliar: '))

while filmes != 0:
    print('<<APRESENTAÇÃO DOS FILMES>>')
    print('FILME 1: Velozes furiosos 1.')
    print('FILME 2: Jogos vorazes 2.')
    print('FILME 3: Maze runner 1.')
    print('FILME 4: Distrito 13.')
    print('FILME 5: Clube da luta.')


    if filmes == 1:
        filme_1 = int(input('Qual a sua nota para velozes e furiosos 1? '))
    if filmes == 2:
        filme_2 = int(input('Qual a sua nota para jogos vorazes 2? '))
    if filmes == 3:
        filme_3 = int(input('Qual a sua nota para Maze runner 1? '))
    if filmes == 4:
        filme_4 = int(input('Qual a sua nota para Distrito 13? '))
    if filmes == 5:
        filme_5 = int(input('Qual a sua nota para Clube da luta? '))
    saida = input('Deseja sair? [S/N] ')
    if saida == 's':
        break
    filmes = int(input('Filmes de 1 a 5 para avaliar: '))
