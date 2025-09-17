# Listas e tuplas para criar convidados, confirmar convidados e reconvidar convidados.
convidados = ('Paula', 'Leonardo', 'Eduardo', 'Cleiton')
confirmados = []
nao_confirmados = []

for chamada in convidados:
    confirmando = input(f'Convidado(a) {chamada} confirmado(a)? ')
    if confirmando.capitalize() == 'Sim': # Um if para confirmar os convidados
        confirmados += [chamada]
        print(chamada)
    if confirmando.capitalize() == 'Nao': # Um outro if para saber se o convidado venho ou não
        reconvidando = input(f'Tem certeza que não quer, {chamada}? ') # Reconvidando
        nao_confirmados += [chamada]
        if confirmando.capitalize() == 'nao': # Caso mude de idéia, colocado na lista dos confirmados
            confirmados += [chamada]
        print(chamada)

# Convidados confirmados e não confirmados.
for aceitos in confirmados:
    print(f'Convidados confirmados: {aceitos}.')
for nao_aceitos in nao_confirmados:
    print(f'Convidados não confirmados: {nao_aceitos}.')
