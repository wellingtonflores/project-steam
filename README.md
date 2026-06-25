# Steam Games: Pipeline ETL & Data Analytics

Este projeto de engenharia e análise de dados automatiza a extração, tratamento e carregamento de informações da base de jogos da Steam. O objetivo principal é fornecer insumos estruturados para responder a perguntas estratégicas de negócio, tais como as faixas de preço que geram maior faturamento e como a frequência de descontos impacta o volume estimado de vendas.

> 📊 **Dashboard Interativo:** Você pode explorar este e outros relatórios de forma totalmente interativa (aplicando filtros dinâmicos e navegando pelas abas) diretamente no meu **[Portfólio de Dados &amp; BI](https://portfolio-ten-jet-epbc57i73d.vercel.app/)**.

---

## Sobre o Projeto

Este projeto processa uma base de dados volumosa de jogos da Steam contendo informações brutas e não estruturadas. A solução automatiza esse fluxo em três etapas principais:

1. **Extração e Filtragem:** Leitura dos dados brutos e seleção de variáveis-chave como nome do jogo, preço, contagem de descontos/DLCs e estimativas de usuários.
2. **Tratamento e Higienização:** Correção de registros sem identificação, preenchimento de campos nulos e conversão de dados textuais de vendas em valores numéricos normalizados.
3. **Carga e Análise:** Armazenamento dos dados tratados em um banco relacional para a execução de consultas SQL estruturadas que alimentam dashboards de Business Intelligence.

---

## Tecnologias Utilizadas

- **Python 3:** Linguagem de programação utilizada para a automação do fluxo.
- **Pandas:** Biblioteca para manipulação e tratamento de dados em memória.
- **PostgreSQL:** Banco de dados relacional para armazenamento seguro dos dados estruturados.
- **SQL:** Linguagem utilizada para a modelagem das consultas analíticas de negócio.
- **SQLAlchemy & psycopg2:** Bibliotecas de integração e conexão entre a aplicação Python e o banco de dados.

---

## Estrutura do Pipeline (ETL)

O processamento dos dados foi dividido nas seguintes etapas lógicas dentro da pipeline:

### Extração (Extract)

- Leitura do arquivo original `games.csv` localizado no diretório `data/`.

### Transformação (Transform)

- Seleção das colunas relevantes para otimização do uso de memória.
- Eliminação de linhas sem identificação de nome (`Name`).
- Tratamento de valores ausentes na coluna de categorias (`Tags`), definindo-os como "Não Informado".
- **Engenharia de Atributos:** Padronização das faixas de estimativa de vendas (ex: converter o texto "10000-20000" no valor numérico médio de `15000`), permitindo a realização de cálculos financeiros agregados.

### Carga (Load)

- Envio em lote dos dados higienizados para a tabela `steam_games` no PostgreSQL.

---

## Como Rodar o Projeto na sua Máquina

### 1. Pré-requisitos

- Python (versão 3.8 ou superior)
- Instância ativa do PostgreSQL

---

### 2. Configurando o Banco de Dados

1. Crie um banco de dados vazio chamado `steam_games` através do console ou do seu gerenciador de preferência:
   ```sql
   CREATE DATABASE steam_games;
   ```
2. Caso as credenciais do seu PostgreSQL local (usuário, senha ou porta) sejam diferentes das credenciais padrão do projeto, faça o ajuste nos arquivos:
   - [`create_db.py`](file:///C:/Users/wellington-flores/Desktop/project-steam/scripts/create_db.py#L7) (linha 7)
   - [`etl_steam.py`](file:///C:/Users/wellington-flores/Desktop/project-steam/scripts/etl_steam.py#L53) (linha 53)

---

### 3. Preparando o Ambiente Python

Execute os comandos no terminal a partir da raiz do projeto:

1. **Instalação das dependências:**
   ```bash
   pip install -r requirements.txt
   ```

---

### 4. Executando a Automação

1. **Criação da tabela:**
   ```bash
   python scripts/create_db.py
   ```
2. **Execução da pipeline ETL:**
   ```bash
   python scripts/etl_steam.py
   ```

---

### 5. Consultando as Análises de Negócios

Após a finalização da carga, execute a consulta do arquivo [`analise_preco_vs_desconto.sql`](file:///C:/Users/wellington-flores/Desktop/project-steam/database/analise_preco_vs_desconto.sql) no banco de dados.

A consulta classifica os jogos nas seguintes faixas de preço em dólar:

- **Gratuito:** $ 0.00
- **Barato:** até $ 20.00
- **Médio:** de $ 20.01 a $ 50.00
- **Premium:** acima de $ 50.00

_Nota: Embora a base de dados original da Steam traga os valores nativos em Dólares (USD) devido à origem global dos dados, as visualizações de faturamento no dashboard do Power BI podem ser apresentadas em Reais (R$) aplicando-se a devida taxa de conversão ou formatação local para apresentação corporativa._

---

## Estrutura de Pastas do Projeto

- `data/`: Arquivos brutos de entrada (`games.csv`).
- `database/`: Scripts SQL de DDL (criação de tabelas) e consultas analíticas.
- `scripts/`: Códigos Python do processo de conexão e ETL.
- `requirements.txt`: Dependências do ambiente Python.
