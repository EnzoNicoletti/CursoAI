# 💻 Projeto Integrado — Análise de Dados, SQL e Front-End Industrial

## 📌 Sobre o Projeto

Este repositório reúne atividades práticas desenvolvidas com foco em:

- 📊 Análise de dados com Python e Pandas
- 🗄️ Consultas e manipulação de dados SQL
- 🌐 Desenvolvimento Front-End com HTML
- 🏭 Contexto industrial e educacional

O projeto foi criado com finalidade acadêmica e prática, simulando cenários reais de produção industrial, controle de estoque e divulgação institucional.

---

# 🚀 Tecnologias Utilizadas

## 📊 Back-End / Dados
- Python 3
- Pandas
- CSV

## 🗄️ Banco de Dados
- SQL
- MySQL / PostgreSQL / SQLite (compatível dependendo da adaptação)

## 🌐 Front-End
- HTML5
- CSS3
- JavaScript

---

# 📁 Estrutura do Projeto

```bash
📦 nome-do-repositorio
 ┣ 📄 relatorio.py
 ┣ 📄 consultas.sql
 ┣ 📄 producao_textil.csv
 ┣ 📄 estoque_producao.csv
 ┣ 📄 index.html
 ┗ 📄 README.md
```

---

# 📄 Explicação dos Arquivos

## 🐍 relatorio.py
Script desenvolvido em Python utilizando a biblioteca Pandas.

### Funcionalidades:
- Leitura do arquivo `producao_textil.csv`
- Limpeza e validação de dados
- Geração de relatórios de produção
- Agrupamento por máquina e turno
- Exibição de resultados no terminal

---

## 🗄️ consultas.sql
Arquivo contendo consultas SQL voltadas para um sistema de estoque industrial.

### Contém:
- Relatórios gerenciais
- Consultas de estoque
- Produtos abaixo do mínimo
- Agrupamentos e análises
- Filtros e métricas industriais

---

## 📊 producao_textil.csv
Base de dados utilizada pelo script Python.

### Possui informações como:
- ID da máquina
- Turno
- Quantidade produzida
- Data de produção

---

## 📦 estoque_producao.csv
Base de dados utilizada nas análises SQL.

### Contém:
- Produtos
- Quantidade em estoque
- Limite mínimo
- Categorias
- Dados de movimentação

---

## 🌐 index.html
Landing page institucional desenvolvida para divulgação de cursos do SENAI de Jaú/SP.

### Funcionalidades:
- Interface moderna e responsiva
- Cadastro e listagem de cursos
- Pesquisa de cursos
- Simulação de área de alunos e colaboradores
- Estrutura focada em UI/UX e acessibilidade

---

# ⚙️ Requisitos para Execução

Antes de executar o projeto, tenha instalado:

## 📌 Requisitos Gerais
- Git
- Navegador web moderno
- Python 3+

## 📌 Bibliotecas Python
- Pandas

---

# 🔧 Instalação do Projeto

## 1️⃣ Clonar o repositório

```bash
git clone https://github.com/seu-usuario/nome-do-repositorio.git
```

---

## 2️⃣ Acessar a pasta do projeto

```bash
cd nome-do-repositorio
```

---

# 🐍 Como Executar o Script Python

## 📌 Instalar dependências

```bash
pip install pandas
```

---

## 📌 Executar o relatório

```bash
python relatorio.py
```

### ✅ Resultado esperado
O terminal exibirá:
- Relatórios por máquina
- Relatórios por turno
- Dados processados e validados

---

# 🗄️ Como Executar as Consultas SQL

## 📌 Importar os dados CSV no banco

Você pode utilizar:
- MySQL
- PostgreSQL
- SQLite
- DBeaver
- phpMyAdmin

---

## 📌 Executar o arquivo SQL

Após criar/importar a tabela correspondente ao CSV:

```sql
SOURCE consultas.sql;
```

Ou copie e execute as queries diretamente no seu SGBD favorito.

---

# 🌐 Como Executar a Página HTML

## 📌 Abrir no navegador

Basta abrir o arquivo:

```bash
index.html
```

Ou utilizar um servidor local.

---

## 📌 Exemplo com VS Code + Live Server

1. Instale a extensão **Live Server**
2. Clique com botão direito no `index.html`
3. Selecione:

```bash
Open with Live Server
```

---

# 💻 Exemplos de Comandos no Terminal

## 📥 Clonar projeto

```bash
git clone https://github.com/seu-usuario/nome-do-repositorio.git
```

## 📂 Entrar na pasta

```bash
cd nome-do-repositorio
```

## 📦 Instalar dependências

```bash
pip install pandas
```

## ▶️ Executar Python

```bash
python relatorio.py
```

---

# 🎯 Objetivos Educacionais

Este projeto foi desenvolvido para praticar:

- 📊 Manipulação e análise de dados
- 🗄️ Consultas SQL
- 🏭 Cenários industriais
- 🌐 Desenvolvimento front-end
- 📁 Organização de projetos
- 🧠 Boas práticas de programação

---

# 📚 Conceitos Aplicados

## 📊 Python e Pandas
- Leitura de CSV
- Tratamento de dados
- Agrupamentos
- Relatórios

## 🗄️ SQL
- SELECT
- WHERE
- GROUP BY
- HAVING
- ORDER BY
- Relatórios gerenciais

## 🌐 Front-End
- HTML semântico
- Responsividade
- UI/UX
- Componentização
- Acessibilidade

---

# 🛠️ Melhorias Futuras

- [ ] Integração com banco de dados real
- [ ] Dashboard com gráficos
- [ ] Exportação de relatórios em PDF
- [ ] API para integração dos dados
- [ ] Melhorias visuais na landing page

---

# 📄 Licença

Este projeto está disponível para fins educacionais e estudos.

---

# 🚀 Obrigado por visitar este repositório!

Se este projeto foi útil para você, considere deixar uma ⭐ no GitHub.