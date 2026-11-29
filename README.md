# Sistema Web em Flask (Arquitetura MVC) com CRUD Completo e Upload de Imagens

Projeto de backend completo construído em **Flask** seguindo rigorosamente a arquitetura **MVC** (Model-View-Controller), com persistência em banco de dados relacional via **SQLAlchemy**, controle de acesso baseado em papéis (**RBAC** - Usuário Comum e Administrador), **CRUD completo** e **upload de foto de perfil**.

---

## 1. Arquitetura MVC Implementada

A estrutura modular separa claramente as responsabilidades do sistema:

```text
meu_projeto_flask/
│
├── app/
│   ├── __init__.py                # Application Factory (create_app) e inicialização do ORM
│   ├── config.py                  # Configurações, diretório de uploads e .env
│   ├── models/                    # Camada Model (Mapeamento ORM)
│   │   └── user.py                # Modelo User: id, nome, email, senha, tipo_usuario, foto_perfil
│   ├── controllers/               # Camada Controller (Regras de negócio e rotas)
│   │   ├── auth_controller.py     # Autenticação: /cadastro, /login e /logout
│   │   ├── user_controller.py     # Usuário comum: / (index) e /perfil com upload de foto
│   │   └── admin_controller.py    # CRUD Admin: /admin/usuarios, /novo, /editar, /excluir
│   ├── templates/                 # Camada View (Templates Jinja2 com herança)
│   │   ├── base.html              # Template mestre com navbar dinâmica e flash messages
│   │   ├── index.html             # Página inicial com cards do sistema
│   │   ├── login.html             # Formulário de login
│   │   ├── cadastro.html          # Formulário de cadastro de usuários
│   │   ├── perfil.html            # Área de perfil com edição de dados e foto
│   │   └── admin_lista.html       # Painel administrativo com CRUD completo e modais
│   └── static/
│       ├── style.css              # Estilos modernos, responsivos e tokens de design
│       └── uploads/avatars/       # Armazenamento das fotos de perfil enviadas
│
├── tests/
│   └── test_crud.py               # Testes automatizados de integração
├── .env                           # Chaves criptográficas e URI de conexão do banco
├── requirements.txt               # Relação de dependências do Python
└── run.py                         # Ponto de entrada com criação de tabelas, migração e seed
```

---

## 2. Novas Funcionalidades Adicionadas

### 👤 Edição de Perfil do Usuário
* Visualização da foto de perfil atual (ou avatar padrão).
* Alteração de Nome Completo.
* Redefinição de Senha.
* **Upload de Foto de Perfil** com suporte a formatos `JPG`, `PNG`, `WEBP` e `GIF`, salvando os arquivos de forma segura com nomes únicos (`UUID`).

### 🛠️ CRUD Completo no Painel Administrativo (`/admin/usuarios`)
* **Create (Criar):** Formulário integrado para cadastrar novos usuários e definir permissões (`comum` ou `admin`) e foto opcional.
* **Read (Listar):** Tabela responsiva com miniaturas dos avatares, identificador, nome, e-mail e badges de status.
* **Update (Editar):** Modal de edição permitindo alterar nome, e-mail, permissões, senha e foto de qualquer usuário.
* **Delete (Excluir):** Botão com confirmação para exclusão no banco de dados (com proteção que impede o admin de deletar a própria conta ativa).

---

## 3. Credenciais Padrão de Acesso

| Perfil | E-mail | Senha | Acesso |
| :--- | :--- | :--- | :--- |
| **Administrador** | `admin@email.com` | `admin123` | Acesso completo, Perfil e Painel Admin com CRUD |
| **Usuário Comum** | `marlon@email.com` | `senha123` | Acesso à Home e Edição de Perfil (`/perfil`) |

---

## 4. Como Executar

### 1. Iniciar o Servidor Flask
No PowerShell:
```powershell
cd meu_projeto_flask
.\venv\Scripts\python.exe run.py
```
Acesse no navegador: **`http://127.0.0.1:5000`**

### 2. Rodar os Testes Automatizados
```powershell
.\venv\Scripts\python.exe tests\test_crud.py
```
