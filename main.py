
def solucao_com_for():
    print("--- Solução com laço FOR (Ordem Decrescente) ---")
    for i in range(20, 0, -1):
        if i == 13:
            continue
        print(f"Andar: {i}")
    print("\n")

def solucao_com_while():
    print("--- Solução com laço WHILE (Ordem Decrescente) ---")
    andar = 20
    while andar >= 1:
        if andar != 13:
            print(f"Andar: {andar}")
        andar -= 1
    print("\n")

def solucao_com_while_break():
    print("--- Solução com laço WHILE (Alternativa com condicional interna) ---")
    andar = 20
    while True:
        if andar == 13:
            andar -= 1
            continue
        print(f"Andar: {andar}")
        andar -= 1
        if andar < 1:
            break
    print("\n")

if __name__ == "__main__":
    solucao_com_for()
    solucao_com_while()
    solucao_com_while_break()
