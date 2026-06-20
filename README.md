# Desafio de etapa do processo seletivo - Envio automático de mensagens pelo Whatsapp

Foi criado um script em Python que lê os contatos cadastrados em uma tabela do Supabase e os envia, pelo Z-API, uma mensagem personalizada pedido: "Olá, (nome do contato) tudo bem com você?

# O que foi usado:
- VSCODE
- Supabase
- Z.API
- Bibliotecas usadas: supabase-py, requests, python-dotenv

# Criação da tabela no Supabase:
- Foi criado um projeto gratuito no site da supabase
- No Table Editor, criei uma tabela chamada "contatos" para ter registro dos números que iriam ser recebidos as mensagens, foram o total de 3 contatos registrados
- Os contatos não estavam sendo lidos pela API, porque precisava ser criado uma policy de RLS, possibilitando a leitura e execução dos contatos da tabela pelo VSCODE

# Variaveis do Ambiente .env:

- No começo do projeto, criei um projeto com as variavéis que pegam dados dos programas utilizados Supabase e Z-API, para terem registro e conseguir enviar as mensagens requisitadas
- Os tipos de arquivos foram: SUPABASE_URL, SUPABASE_KEY, ZAPI_INSTANCE_ID, ZAPI_TOKEN, ZAPI_CLIENT_TOKEN
- Todos foram retirados de seus devidos sites.

# Como rodar

- Clone do repositório, para ter um projeto no GitHub e pode ser testado por outra pessoa, usando o comando: 'git clone (url)'. O link do repositório do meu GitHub
- Depois, criar uma pasta 'cd b2b-desafio'. Sem aspas
- Criar e ativar o ambiente virtual 'python -m venv venv'. Depois ativar '.\venv\Scrpits\Activate' Windows. Sistema Mac 'source venv/bin/activate'
- Instalar as bibliotecas 'pip install supabase python-dotenv requests'
- Precisa ser criado o próprio arquivo .env
- Rodar o programa no terminal


