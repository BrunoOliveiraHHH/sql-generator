```markdown
# 🚀 SQL Generator Pro

Gerador profissional de scripts SQL com interface web moderna. Suporta INSERT com múltiplas linhas, UPDATE, SELECT com JOIN e DELETE.

![Version](https://img.shields.io/badge/version-2.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![Flask](https://img.shields.io/badge/flask-2.3.3-red)
![License](https://img.shields.io/badge/license-MIT-yellow)

## ✨ Funcionalidades

### 📝 INSERT Múltiplas Linhas
- Gera um único comando INSERT com múltiplos VALUES
- Interface visual para adicionar várias colunas
- Cada coluna pode ter valores para múltiplas linhas
- Validação automática de consistência (mesmo número de valores por coluna)
- Pré-visualização em tempo real da estrutura

### ✏️ UPDATE
- Suporte a múltiplas colunas para atualização (SET)
- Condições WHERE obrigatórias por segurança
- Interface intuitiva para adicionar condições

### 🔍 SELECT com JOIN
- Suporte a INNER, LEFT, RIGHT e FULL JOIN
- Múltiplos JOINs permitidos
- Condições WHERE opcionais
- Seleção personalizada de colunas

### 🗑️ DELETE
- Condições WHERE obrigatórias (segurança)
- Interface simples e segura

### 🎯 Recursos Extras
- Botão para copiar SQL gerado
- Validações em tempo real
- Interface responsiva (funciona em mobile)
- Animações suaves
- Feedback visual claro de erros e sucesso
- Pré-visualização da estrutura antes de gerar

## 📋 Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

## 🔧 Instalação

### 1. Clone o repositório ou crie a estrutura de pastas

```bash
# Criar estrutura de diretórios
mkdir sql_generator
cd sql_generator
mkdir models services templates static
```

### 2. Instale as dependências

```bash
pip install flask flask-cors
```

### 3. Crie os arquivos necessários

Crie os seguintes arquivos nas pastas correspondentes:

```
sql_generator/
├── app.py                 # Aplicação principal Flask
├── models/
│   ├── __init__.py
│   ├── column_model.py    # Modelo de coluna
│   ├── table_model.py     # Modelo de tabela
│   └── join_model.py      # Modelo de JOIN
├── services/
│   ├── __init__.py
│   ├── sql_generator.py   # Gerador de SQL
│   └── validator.py       # Validações
├── templates/
│   └── index.html         # Interface web
└── static/
    └── style.css          # Estilos CSS
```

### 4. Execute a aplicação

```bash
python app.py
```

### 5. Acesse no navegador

```
http://localhost:5000
```

## 🎯 Como Usar

### Exemplo 1: INSERT com múltiplas linhas

**Cenário:** Inserir 3 produtos de uma vez

1. Selecione a aba **"INSERT Múltiplo"**
2. Preencha:
   - Schema: `vendas` (opcional)
   - Tabela: `produtos`
3. Adicione colunas:
   - Coluna `nome` com valores: `Notebook`, `Mouse`, `Teclado`
   - Coluna `preco` com valores: `2500.00`, `89.90`, `150.00`
   - Coluna `estoque` com valores: `10`, `50`, `30`
4. Clique em **"Gerar INSERT"**

**Resultado:**
```sql
INSERT INTO vendas.produtos (nome, preco, estoque) VALUES 
    ('Notebook', '2500.00', '10'),
    ('Mouse', '89.90', '50'),
    ('Teclado', '150.00', '30');
```

### Exemplo 2: UPDATE com condição

**Cenário:** Atualizar o preço de um produto específico

1. Selecione a aba **"UPDATE"**
2. Preencha:
   - Schema: `vendas`
   - Tabela: `produtos`
3. Colunas para atualizar:
   - `preco` = `1999.90`
4. Condições WHERE:
   - `id` = `1`
5. Clique em **"Gerar UPDATE"**

**Resultado:**
```sql
UPDATE vendas.produtos SET preco = '1999.90' WHERE id = '1';
```

### Exemplo 3: SELECT com JOIN

**Cenário:** Listar pedidos com dados do cliente

1. Selecione a aba **"SELECT com JOIN"**
2. Preencha:
   - Schema: `vendas`
   - Tabela principal: `pedidos`
   - Colunas: `id, data, total, cliente_nome`
3. Adicionar JOIN:
   - Tabela JOIN: `clientes`
   - Coluna principal: `cliente_id`
   - Coluna JOIN: `id`
   - Tipo: `INNER JOIN`
4. Clique em **"Gerar SELECT"**

**Resultado:**
```sql
SELECT id, data, total, cliente_nome FROM vendas.pedidos 
INNER JOIN vendas.clientes ON cliente_id = id;
```

### Exemplo 4: DELETE seguro

**Cenário:** Remover usuário inativo

1. Selecione a aba **"DELETE"**
2. Preencha:
   - Schema: `public`
   - Tabela: `usuarios_inativos`
3. Condições WHERE:
   - `id` = `99`
4. Clique em **"Gerar DELETE"**

**Resultado:**
```sql
DELETE FROM public.usuarios_inativos WHERE id = '99';
```

## 🏗️ Arquitetura do Projeto

```
sql_generator/
│
├── app.py                      # Controlador principal (Flask)
│   ├── @app.route('/')         # Página inicial
│   ├── @app.route('/api/generate/insert')   # Endpoint INSERT
│   ├── @app.route('/api/generate/update')   # Endpoint UPDATE
│   ├── @app.route('/api/generate/select')   # Endpoint SELECT
│   └── @app.route('/api/generate/delete')   # Endpoint DELETE
│
├── models/                      # Camada de Modelos (Dados)
│   ├── column_model.py         # Coluna com múltiplos valores
│   ├── table_model.py          # Tabela com schema e colunas
│   └── join_model.py           # JOIN entre tabelas
│
├── services/                    # Camada de Serviços (Lógica)
│   ├── sql_generator.py        # Geração de comandos SQL
│   └── validator.py            # Validações de segurança
│
├── templates/                   # Camada de Apresentação
│   └── index.html              # Interface web (HTML/JS)
│
└── static/                      # Recursos estáticos
    └── style.css               # Estilos CSS responsivo
```

## 🔄 Fluxo de Dados

```
1. Usuário preenche o formulário na interface web
2. JavaScript coleta os dados e envia para a API (fetch)
3. Flask recebe a requisição POST na rota correspondente
4. Validator verifica se os dados são válidos
5. SQLGenerator constrói o comando SQL
6. API retorna JSON com o SQL gerado
7. Interface web exibe o resultado e permite copiar
```

## 🛡️ Segurança

- **DELETE/UPDATE**: Condição WHERE obrigatória (evita operações em massa acidentais)
- **Validação de tipos**: Verifica se todas as colunas têm o mesmo número de valores
- **Escapamento de strings**: Aspas simples são escapadas automaticamente
- **CORS habilitado**: Permite integração com outras aplicações

## 📦 Dependências

```txt
Flask==2.3.3      # Framework web
flask-cors==4.0.0 # Permite requisições cross-origin
```

## 🎨 Interface

### Cores e Estilos
- **Gradiente roxo/azul** no background
- **Cards com sombra** para visualização clara
- **Feedback visual** com cores:
  - ✅ Verde para sucesso
  - ❌ Vermelho para erros
  - ⚠️ Amarelo para avisos

### Responsividade
- Desktop: layout expansivo com cards lado a lado
- Tablet: colunas se reorganizam
- Mobile: layout vertical otimizado para toque

## 📊 Exemplos de Uso Real

### E-commerce
```sql
-- Inserir produtos em lote
INSERT INTO produtos (nome, preco, categoria) VALUES 
    ('Camiseta', '49.90', 'Vestuário'),
    ('Calça', '129.90', 'Vestuário'),
    ('Tênis', '199.90', 'Calçados');

-- Buscar pedidos com dados do cliente
SELECT p.id, p.total, c.nome 
FROM pedidos p 
INNER JOIN clientes c ON p.cliente_id = c.id 
WHERE p.status = 'PENDENTE';
```

### Sistema de RH
```sql
-- Atualizar salários
UPDATE funcionarios 
SET salario = '5500.00' 
WHERE departamento_id = '3';

-- Remover funcionários demitidos
DELETE FROM funcionarios 
WHERE data_demissao IS NOT NULL 
AND id = '42';
```

## 🤝 Contribuindo

1. Faça um Fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

Desenvolvido com ❤️ usando Python e Flask.

## 🙏 Agradecimentos

- Flask Framework
- Todos os contribuidores
- Comunidade open-source

## 📞 Suporte

Para dúvidas ou sugestões:
- Abra uma issue no GitHub
- Envie um email para suporte@sqlgenerator.com

---

## 🚀 Quick Start (Resumo para iniciantes)

```bash
# 1. Instalar Python (se não tiver)
# Baixe em python.org

# 2. Criar ambiente virtual (opcional mas recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. Instalar dependências
pip install flask flask-cors

# 4. Executar o projeto
python app.py

# 5. Acessar no navegador
# Abra http://localhost:5000
```

## 📁 Estrutura Mínima para Funcionar

Para o projeto funcionar, você precisa criar estes arquivos:

```bash
# Arquivos obrigatórios (copie o conteúdo do README para cada um)
touch app.py
touch models/__init__.py
touch models/column_model.py
touch models/table_model.py
touch models/join_model.py
touch services/__init__.py
touch services/sql_generator.py
touch services/validator.py
touch templates/index.html
touch static/style.css
```

## 🎯 Casos de Uso Comuns

| Operação | Quando usar | Exemplo |
|----------|-------------|---------|
| **INSERT Múltiplo** | Inserir muitos registros de uma vez | Importação de planilha, migração de dados |
| **UPDATE** | Corrigir ou atualizar dados específicos | Ajuste de preços, correção de informações |
| **SELECT com JOIN** | Buscar dados relacionados em várias tabelas | Relatórios, dashboards, consultas complexas |
| **DELETE** | Remover dados indesejados | Limpeza de dados antigos, exclusão lógica |

---

**⭐ Não esqueça de dar uma estrela se este projeto te ajudou!**
```****