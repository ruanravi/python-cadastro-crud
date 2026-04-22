cadastro = [
  {"nome": "Maria", "idade": 30, "email": "maria@email.com"},
  {"nome": "Lucas", "idade": 26, "email": "lucas@gmail.com"},
  {"nome": "Diego", "idade": 22, "email": "diego@gmail.com"},
]

def exibir_opcoes():
    print("\nOpção 1: Adicionar Pessoa")
    print("Opção 2: Mostrar Contatos")
    print("Opção 3: Remover Contatos")
    print("Opção 4: Buscar Contatos")
    print("Opção 7: Sair do Programa")

def adicionar_pessoa(lista):
    nome = input("Qual seu nome: ").lower().strip()
    
    while True:
        try:
            idade = int(input("Qual sua idade: "))
            break
        except ValueError:
            print("❌ Erro: Digite um número válido para a idade!")
            
    email = input("Digite seu email: ").lower().strip()
    
    novo_cadastro = {
        "nome": nome,
        "idade": idade,
        "email": email
    }
    
    lista.append(novo_cadastro)
    print("✅ Adicionado com sucesso!")

def mostrar_cadastro(lista):
    print("\n========= Contatos =========")
    if not lista:
        print("Nenhum contato cadastrado no momento.")
    else:
        for pessoa in lista:
            print(f"Nome: {pessoa['nome'].title()}")
            print(f"Idade: {pessoa['idade']} anos")
            print(f"Email: {pessoa['email']}")
            print("-" * 28) 
    print("============================\n")

def remover_cadastro(lista):
    opcao = input("Remover por NOME ou EMAIL: ").lower().strip()
    encontrado = False
    
    if opcao == "nome":
        nome_remover = input("Digite o nome: ").lower().strip()
        for i in range(len(lista)):
            if lista[i]['nome'] == nome_remover:
                lista.pop(i)
                print(f"🗑️ O cadastro de '{nome_remover.title()}' foi removido!")
                encontrado = True
                break
    elif opcao == "email":
        email_remover = input("Digite o e-mail: ").lower().strip()
        for i in range(len(lista)):
            if lista[i]['email'] == email_remover:
                lista.pop(i)
                print("🗑️ E-mail removido com sucesso!")
                encontrado = True
                break
    else:
        print("⚠️ Escolha inválida. Use 'nome' ou 'email'.")
        return

    if not encontrado:
        print("❌ Registro não encontrado.")

def buscar_cadastro(lista):
    buscar = input("Digite Nome ou E-mail para procurar: ").lower().strip() 
    encontrado = False
    for contato in lista:
        if contato['nome'] == buscar or contato['email'] == buscar:
            print("\n🔍 Contato Encontrado:")
            print(f"Nome: {contato['nome'].title()}") 
            print(f"Idade: {contato['idade']}")
            print(f"Email: {contato['email']}")
            encontrado = True
            break
    if not encontrado:
        print("\n❌ Nenhum contato corresponde a essa busca.")


while True:
    exibir_opcoes()
    opcao = input("\nEscolha uma opção: ")

    if opcao == '1':
        adicionar_pessoa(cadastro)
    elif opcao == '2':
        mostrar_cadastro(cadastro)
    elif opcao == '3':
        remover_cadastro(cadastro)
    elif opcao == '4':
        buscar_cadastro(cadastro)
    elif opcao == '7':
        print("Obrigado pela preferência!! Até Logo..")
        break
    else:
        print("Opção inválida, tente novamente.")