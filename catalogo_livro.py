
def exibir_catalogo(produtos):  
    print("\n📚 Bem vindo à Livraria Página Mágica 📚\n Catálogo de Livros disponíveis: ")
    print("--------------------------------")
    for produto in produtos:
        print(f'ID: {produto["id"]}')
        print(f'Título: {produto["titulo"]}')
        print(f'Autor: {produto["autor"]}')
        print(f'Descrição: {produto["descricao"]}')
        print(f'Preço: {produto["preco"]}')
        print("--------------------------------")

produtos = [
    {"id": 1, "titulo":"O Hobbit", "autor":"J.R.R. Tolkien", "descricao": "Uma aventura de fantasia onde Bilbo Bolseiro, um hobbit pacato, é levado por Gandalf e um grupo de anões a uma jornada cheia de perigos para recuperar um tesouro guardado pelo dragão Smaug.", "preco": 49.90 },
    {"id": 2, "titulo":"Dom Casmurro", "autor":"Machado de Assis", "descricao": "Romance clássico brasileiro narrado por Bentinho, que revisita sua vida para tentar entender se sua esposa Capitu realmente o traiu. A história é marcada pela dúvida e pela ambiguidade psicológica.", "preco": 39.90 },
    {"id": 3, "titulo":"1984", "autor":"George Orwell", "descricao": "Uma distopia sombria onde o governo totalitário vigia tudo e controla até o pensamento das pessoas. Winston Smith, funcionário do regime, começa a questionar a verdade imposta pelo Estado.", "preco": 59.90 },
    {"id": 4, "titulo":"A Menina que Roubava Livros", "autor":"Markus Zusak", "descricao": "Narrado pela própria Morte, o livro acompanha Liesel, uma menina alemã durante a Segunda Guerra Mundial, que encontra esperança e força nos livros enquanto o mundo ao seu redor desmorona.", "preco": 44.90 },
    {"id": 5, "titulo":"O Pequeno Príncipe", "autor":"Antoine de Saint-Exupéry", "descricao": "Um conto poético e filosófico sobre um pequeno príncipe que viaja entre planetas e encontra diferentes personagens, aprendendo lições sobre amizade, amor, perda e a essência das coisas.", "preco": 29.90 }
    ]


exibir_catalogo(produtos)


def adicionar_livro():
    carrinho = []

    while True:
        novo_produto = input("Digite o ID do livro para adicionar ao carrinho ou 'sair': ")

        if novo_produto == 'sair':
            break
        try:
            id_livro = int(novo_produto)

        except:
            print("❌ Digite apenas números ou 'sair'.")
            continue

        livro_encontrado = None
        for produto in produtos:
            if produto["id"] == id_livro:
                livro_encontrado = produto
                break

        if livro_encontrado:
            carrinho.append(livro_encontrado)
            print(f"✔ Livro '{livro_encontrado['titulo']}' adicionado ao carrinho!")
        else:
            print("❌ ID não encontrado no catálogo.")


    print("\n 📚 Livros no carrinho:")
    print("----------------------")
    for livro in carrinho:
        print(f"ID: {livro['id']}")
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Preço: R$ {livro['preco']}")
        print("----------------------")

adicionar_livro()



