import time

#Variáveis Globais
grid = [' ']
grid *= 9

p1 = {
    "marcacao": ''
}

p2 = {
    "marcacao": ''
}

#Grid
def PrintGrid():
    for n, square in enumerate(grid):
        if (n+1)%3 == 0:
            print(square)
        else:
            print(f"{square} |", end=" ")
    print("\n--------------\n")

def JogarNoGrid(marcacao):
    jogada = int(input("Jogar onde: "))
    grid[jogada] = marcacao
    print("\n--------------\n")

#Menus
def MenuInicial():
    print("JOGO DA VELHA\n")
    print("1. Jogar Contra IA")
    print("2. Jogar Contra Player\n")
    modo_jogo = int(input("Opcao: "))
    print("\n--------------\n")
    return modo_jogo
    
def EscolhaMarcacao():
    print("Player 1, escolha sua marcacao:")
    print("1. X")
    print("2. O\n")
    escolha_marcacao = int(input("Opcao: "))
    print("\n--------------\n")

    if escolha_marcacao == 1:
        p1["marcacao"] = 'X'
        p2["marcacao"] = 'O'
    else:
        p1["marcacao"] = 'O'
        p2["marcacao"] = 'X'

#Jogo
def Jogo(modo_jogo, ia , pvp):
    turno_p1 = True
    EscolhaMarcacao()

    while(True):
        PrintGrid()

        if turno_p1:
            JogarNoGrid(p1["marcacao"]) 
        elif not turno_p1:
            if modo_jogo == pvp:
                JogarNoGrid(p2["marcacao"]) 
            elif modo_jogo == ia:
                print("Vez da IA")
                print("\n--------------\n")
                time.sleep(2)
                
        turno_p1 = not turno_p1
  
#Main
while(True):
    modo_jogo = MenuInicial() 
    Jogo(modo_jogo, 1, 2)


###PSEUDOCODIGO PARA COLOCAR IA DEPOIS###

# Terminal - Diz se o game state é final
# Value - retorna o valor do estado terminal 0, 1, -1
# Player - diz se é turno do max ou min
# Actions - retorna ações possíveis no game state atual
# Result - Recebe um game state e uma ação e retornma o novo game state

# def Minimax(s):
#     if Terminal(s):
#         return Value(s)
    
#     if Player(s) == MAX:
#         value = -infinity
#         for a in Action(s):
#             value = Max(value, Minimax(Result(s, a)))
#         return value
    
#     if Player(s) == MIN:
#         value = infinity
#         for a in Action(s):
#             value = Min(value, Minimax(Result(s, a)))
#         return value
    