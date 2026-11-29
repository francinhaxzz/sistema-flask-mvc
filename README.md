# Sistema Web em Flask (Arquitetura MVC)

Projeto de backend completo construído em **Flask** seguindo rigorosamente a arquitetura **MVC** (Model-View-Controller), com persistência em banco de dados relacional via **SQLAlchemy** e controle de acesso baseado em papéis (**RBAC** - Usuário Comum e Administrador).

---

## 1. Arquitetura MVC Implementada

A estrutura modular separa claramente as responsabilidades do sistema:

```text
meu_projeto_flask/
│
├── app/
│   ├── __init__.py                # Application Factory (create_app) e inicialização do ORM
│   ├── config.py                  # Configurações e variáveis de ambiente (.env)
│   ├── models/                    # Camada Model (Mapeamento ORM)
│   │   └── user.py                # Modelo User com campos id, nome, email, senha e tipo_usuario
│   ├── controllers/               # Camada Controller (Regras de negócio e rotas)
│   │   ├── auth_controller.py     # Autenticação: /cadastro, /login e /logout
│   │   ├── user_controller.py     # Usuário comum: / (index) e /perfil protegido
│   │   └── admin_controller.py    # Painel do Admin: /admin/usuarios (RBAC)
│   ├── templates/                 # Camada View (Templates Jinja2 com herança)
│   │   ├── base.html              # Template mestre com navbar responsiva e flash messages
│   │   ├── index.html             # Página inicial com cards explicativos
│   │   ├── login.html             # Formulário de login
│   │   ├── cadastro.html          # Formulário de cadastro de usuários
│   │   ├── perfil.html            # Área exclusiva do usuário logado
│   │   └── admin_lista.html       # Painel administrativo com listagem de usuários
│   └── static/
│       └── style.css              # Estilização completa, moderna e responsiva
│
├── .env                           # Chaves criptográficas e URI de conexão do banco
├── requirements.txt               # Relação de dependências do Python
└── run.py                         # Ponto de entrada (Entry point) com sincronização do banco
```

---

## 2. Tecnologias Utilizadas
* **Python 3.12**
* **Flask 3.0**
* **Flask-SQLAlchemy 3.1** & **SQLAlchemy 2.0**
* **Jinja2** (Engine de renderização de templates)
* **python-dotenv**
* **PyMySQL** & **SQLite** (Multi-banco configurável)

---

## 3. Credenciais de Acesso de Teste

O banco de dados é inicializado automaticamente com as seguintes contas padrão:

| Tipo | E-mail | Senha | Permissões |
| :--- | :--- | :--- | :--- |
| **Administrador** | `admin@email.com` | `admin123` | Acesso completo ao sistema e ao Painel Admin (`/admin/usuarios`) |
| **Usuário Comum** | `marlon@email.com` | `senha123` | Acesso à Home e ao Perfil de Usuário (`/perfil`) |

*(Você também pode cadastrar novos usuários livremente na tela de Cadastro).*

---

## 4. Instruções de Execução

### 1. Ativar o Ambiente Virtual
* **Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
* **Linux / macOS:**
  ```bash
  source venv/bin/activate
  ```

### 2. Instalar Dependências (se necessário)
```bash
pip install -r requirements.txt
```

### 3. Iniciar o Servidor Flask
```bash
python run.py
```
Acesse no seu navegador: **`http://127.0.0.1:5000`**

---

## 5. Configuração do Banco de Dados (.env)

Por padrão, o projeto utiliza **SQLite** para funcionamento imediato sem necessidade de instalação de servidores adicionais.

Caso queira utilizar o **MySQL / MariaDB**, basta editar o arquivo `.env`:
```env
SECRET_KEY=sua_chave_secreta_super_segura_123
DATABASE_URL=mysql+pymysql://root:senha123@localhost:3306/meu_banco_flask
```
E criar a base no MySQL Workbench conforme o script:
```sql
CREATE DATABASE IF NOT EXISTS meu_banco_flask CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
