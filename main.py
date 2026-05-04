
alunos = []

def menu():
    print("====== MENU PRINCIPAL ======")
    print("1 - Cadastrar aluno")
    print("2 - Cadastrar nota")
    print("3 - Listar")
    print("4 - Sair")


def cadastrar_nome():
    nome = input("Digite o nome: ")
    return nome
    
def cadastrar_notas():
    try:
        nota1 = float(input("Digite a primeira nota: "))
        while nota1 < 0 or nota1 > 10:
            print("A nota deve ser entre 0 e 10.")
            nota1 = float(input("Digite a primeira nota: "))
            
        nota2 = float(input("Digite a segunda nota: "))
        while nota2 < 0 or nota2 > 10:
            print("A nota deve ser entre 0 e 10.")
            nota2 = float(input("Digite a primeira nota: "))
            
        nota3 = float(input("Digite a segunda nota: "))
        while nota3 < 0 or nota3 > 10:
            print("A nota deve ser entre 0 e 10.")
            nota3 = float(input("Digite a primeira nota: "))
        
        
        media = (nota1 + nota2 + nota3) / 3
        print(f"Média: {media:.2f}")
        
        if media >= 6.0:
            print("Status: APROVADO")
        else:
            print("Status: REPROVADO")        
        
        
        return media
        
    except ValueError:
        print("Digite um número válido!")
        return None

while True:
    
    menu()
    
    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Escolha um número: ")
    
    if opcao == 1:
        print("=== Cadastro de aluno ===")    
        nome = cadastrar_nome()
        media = cadastrar_notas()

        if media is not None:
            aluno = {"nome": nome, "media": media}
            alunos.append(aluno)
            print(f"Aluno '{nome}' cadastrado com média {media:.2f}")            
        
    elif opcao == 2:
        print("=== Cadastrar nota (sem nome ainda) ===")
        cadastrar_notas()
        
    elif opcao == 3:
        print("=== Listar alunos ===")
        if not alunos:
            print("Nenhum aluno cadastrado.")
        else:
            for a in alunos:
                status = "APROVADO" if a["media"] >= 6.0 else "REPROVADO"
                print(f"{a['nome']} - Média: {a['media']:.2f} - {status}")
        
    elif opcao == 4:
        print("Saindo...")
        break
    
    else:
        print("Valor errado! ")