Análise de Rede Social (Grafo de Amizades)
Este projeto utiliza Python e a biblioteca NetworkX para modelar, visualizar e analisar as conexões e interações sociais dentro de um grupo (como uma turma de escola, equipe de trabalho ou comunidade).

O script gera um grafo visual das conexões e calcula métricas importantes de centralidade e agrupamento.

📋 Funcionalidades
O script realiza as seguintes análises automaticamente:

Visualização do Grafo: Gera uma imagem visual da rede, onde os nós são as pessoas e as arestas são as conexões (amizades).

Identificação de Líderes (Centralidade de Grau): Identifica quem são as pessoas mais conectadas/populares na rede.

Detecção de Comunidades: Utiliza algoritmos de modularidade para agrupar as pessoas em "bolhas" ou subgrupos de amizade automaticamente.

Identificação de Pontes (Intermediação): Descobre quem são os indivíduos que conectam grupos diferentes (quem serve de ponte entre "panelinhas").

🛠️ Tecnologias Utilizadas
Python 3.x

NetworkX: Para criação e manipulação da estrutura de grafos e algoritmos de redes complexas.

Matplotlib: Para a plotagem e visualização gráfica da rede.

🚀 Como Executar
1. Pré-requisitos
Certifique-se de ter o Python instalado. Em seguida, instale as bibliotecas necessárias executando o comando abaixo no seu terminal:

Bash
pip install networkx matplotlib scipy
(Nota: O scipy é frequentemente necessário para cálculos avançados do NetworkX).

2. Configuração dos Dados
Abra o arquivo do script (main.py ou o nome que você definiu) e edite a lista amizades. Substitua os dados de exemplo pelas conexões reais que você deseja analisar.

O formato deve ser uma lista de tuplas, onde cada par representa uma conexão:

Python
# Exemplo de configuração
amizades = [
    ("Pessoa A", "Pessoa B"),
    ("Pessoa A", "Pessoa C"),
    ("Pessoa D", "Pessoa E"),
    # ... adicione quantas conexões quiser
]
Se houver alguém isolado (sem conexões), você pode adicionar manualmente usando:

Python
G.add_node("Pessoa Isolada")
3. Executando
Rode o script através do terminal ou da sua IDE favorita (VS Code, PyCharm):

Bash
python nome_do_arquivo.py
📊 Exemplo de Saída (Console)
Ao executar o script, além da janela com o desenho do grafo, você verá no terminal informações como:

Plaintext
--- ANÁLISE DA REDE ---

Aluno mais conectado: [Nome da Pessoa]

Grupos (Comunidades) encontrados:
Grupo 1: ['Pessoa A', 'Pessoa B', 'Pessoa C']
Grupo 2: ['Pessoa D', 'Pessoa E']

Aluno que mais conecta grupos (Ponte): [Nome da Pessoa]
🤝 Contribuição
Sinta-se à vontade para fazer um fork deste projeto e submeter pull requests. Sugestões de novos algoritmos de análise social são bem-vindas!

📝 Licença
Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.
