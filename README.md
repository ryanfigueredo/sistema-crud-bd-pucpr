# Sistema CRUD - Gerenciamento de Clientes e Carros

Este sistema Python é a **finalização e implementação** de um projeto completo de Banco de Dados desenvolvido para a disciplina de Banco de Dados da PUC-PR.

## Sobre o Projeto

Este projeto foi desenvolvido **completamente do zero**, desde a modelagem conceitual até a implementação final. O trabalho incluiu:

- **Modelagem completa** (Modelo BR/Conceitual)
- **Projeto lógico do banco de dados**
- **Implementação física no MySQL** (criação do banco, tabelas, relacionamentos, constraints)
- **Sistema CRUD em Python** com interface gráfica (esta aplicação)

Este sistema Python é a parte final que conecta tudo, permitindo interagir com o banco de dados que foi modelado e criado desde o início.

## O que este sistema faz?

É uma aplicação desktop em Python (Tkinter) que permite:

- **CRUD completo de clientes** (Create, Read, Update, Delete)
- **Interface gráfica intuitiva** para gerenciar os dados
- **Segurança**: Senhas armazenadas com hash SHA-256 (não em texto plano)
- **Teste de integridade referencial**: Validação de Foreign Keys entre carros e modelos
- **Tratamento de erros** e validações

## Tecnologias

- **Python 3.x**
- **Tkinter** (Interface gráfica - vem com Python)
- **MySQL Connector** (Conexão com banco de dados)
- **MySQL** (Banco de dados implementado)

## Como rodar

### 1. Clone o repositório

```bash
git clone <url-do-repositorio>
cd tde3-bd
```

### 2. Crie o ambiente virtual

```bash
python3 -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o banco

Edite o arquivo `config.py` e coloque sua senha do MySQL:

```python
DB_PASSWORD = os.getenv('DB_PASSWORD', 'sua_senha_aqui')
```

Ou use variáveis de ambiente:

```bash
export DB_PASSWORD='sua_senha'
```

**Nota:** O banco de dados `loja_tde` já deve estar criado no MySQL com todas as tabelas e relacionamentos implementados conforme o projeto de modelagem.

### 5. Rode a aplicação

```bash
python mySqlPy.py
```

## Estrutura do projeto

```
tde3-bd/
├── mySqlPy.py          # Sistema CRUD em Python (aplicação principal)
├── config.py           # Configurações do banco de dados
├── requirements.txt    # Dependências Python
├── README.md
└── .gitignore
```

## Banco de dados

O banco `loja_tde` foi **modelado e implementado do zero** como parte do projeto completo. Estrutura principal:

**Tabela: cliente**

- idCliente (PK, AUTO_INCREMENT)
- nome (VARCHAR)
- email (VARCHAR)
- usuario (VARCHAR)
- senha (VARCHAR) - armazenada com hash SHA-256

**Tabela: carro**

- idCarro (PK, AUTO_INCREMENT)
- nome (VARCHAR)
- descricao (TEXT)
- valor (DECIMAL)
- fkIdModelo (FK) - referência para tabela modelo

**Tabela: modelo**

- idModelo (PK, AUTO_INCREMENT)
- outros campos conforme modelagem

**Integridade Referencial:** A Foreign Key entre `carro.fkIdModelo` e `modelo.idModelo` garante a integridade referencial. Você pode testar isso tentando cadastrar um carro com um ID de modelo que não existe - o sistema mostrará o erro de constraint.

## Funcionalidades da interface

- **INSERT**: Cadastra novo cliente no banco
- **SELECT ALL**: Lista todos os clientes cadastrados
- **SELECT (Fill)**: Seleciona um cliente da tabela e preenche os campos para edição
- **UPDATE**: Atualiza os dados do cliente selecionado
- **DELETE**: Remove o cliente selecionado (com confirmação)
- **TESTE FK**: Abre janela para testar a integridade referencial ao cadastrar carro

## Trabalho Completo

Este sistema Python representa a **finalização prática** de um projeto completo de Banco de Dados que incluiu:

1. Modelagem conceitual (Modelo BR)
2. Projeto lógico
3. Implementação física no MySQL
4. Sistema de aplicação (este código Python)

Tudo desenvolvido do zero para a disciplina de Banco de Dados da PUC-PR.
