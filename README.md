# API de Figurinhas da Copa do Mundo 2026

## Visão Geral

Projeto de uma API para gerenciar figurinhas da Copa do Mundo 2026. O objetivo era implementar um CRUD completo com:
- Criar, listar, atualizar e deletar figurinhas
- Validação de dados
- Filtros por tipo e posição
- Separação clara de responsabilidades em 4 camadas

---

## Tecnologias Utilizadas

### Por que Python + Flask?
Escolhi Python porque tenho mais familiaridade e experiência com a linguagem. É simples, direto e deixa o foco na arquitetura em vez de complexidades da linguagem. Flask foi escolhido pela mesma razão - tenho experiência com ele e é simples, você vê exatamente o que está acontecendo.

### Por que SQLite?
SQLite foi sugerido na atividade como opção de banco de dados. Além disso, no projeto do meu módulo, Passe Já, utilizamos SQLite para armazenar localmente informações extraídas de documentos. A implementação em arquivo único (figurinhas.db) é simples para o escopo dessa atividade. Sem necessidade de servidor rodando separadamente.

---

## Arquitetura - Organização em 4 Camadas

A API segue um padrão de 4 camadas bem definidas:

```
HTTP Request
    ↓
[Handler]      ← Recebe requisições HTTP
    ↓
[Service]      ← Valida e aplica regras de negócio
    ↓
[Repository]   ← Acessa o banco de dados
    ↓
[Domain]       ← Define as entidades e tipos
```

**Domain**: Define o que é uma figurinha (Figurinha, TipoFigurinha, PosicaoJogador, exceções)

**Repository**: Interface + implementação SQLite. Isola o acesso ao banco de dados

**Service**: Centralizador de validações e lógica de negócio

**Handler**: Rotas HTTP. Mapeia requisições para chamadas de funções

---

## O Que Aprendi Com Essa Organização

Com essa organização em camadas, eu entendi melhor a importancia de separar as responsabilidades dentro do projeto. Cada parte tem um papel claro: o Handler cuida das requisições, o Service concentra as regras e validações, o Repository lida com o banco de dados e o Domain define os principais conceitos da aplicação.

Isso deixou o código mais fácil de entender e de alterar. Se eu preciso mudar uma regra, sei onde procurar. Se preciso mexer no banco, também sei qual camada acessar. Essas camadas ficam fáceis de entender até para quem vê a API pela primeira vez, então vejo que usar isso seria muito bom para quem trabalha em grupo, onde mais de uma pessoa tem acesso ao código. Gostei muito de aprender e implementar essa estrutura de organização pela primeira vez, e pretendo aplicar isso mais vezes em outros projetos. 
---

## Rotas e Endpoints

A API expõe 5 endpoints principais:

| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/figurinha` | Criar figurinha |
| GET | `/figurinha` | Listar figurinhas (com filtros opcionais: ?tipo=comum, ?posicao=Goleiro) |
| GET | `/figurinha/:id` | Obter uma figurinha específica |
| PUT | `/figurinha/:id` | Atualizar figurinha |
| DELETE | `/figurinha/:id` | Deletar figurinha |

---

## Como Rodar

### Instalação

```bash
# Clonar repositório
git clone <seu-repo>
cd ponderada3-backend

# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate  # No Windows: venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

### Executar

```bash
python3 main.py
```

A API estará disponível em `http://127.0.0.1:5000`

---

## Exemplos de Uso

### Criar Figurinha
```bash
curl -X POST http://localhost:5000/figurinha \
  -H "Content-Type: application/json" \
  -d '{
    "numero": "BRA 01",
    "tipo": "comum",
    "posicao": "Goleiro"
  }'
```

### Listar Figurinhas
```bash
# Todas
curl http://localhost:5000/figurinha

# Com filtro por tipo
curl "http://localhost:5000/figurinha?tipo=comum"

# Com filtro por posição
curl "http://localhost:5000/figurinha?posicao=Goleiro"
```

### Obter Uma Figurinha
```bash
curl http://localhost:5000/figurinha/1
```

### Atualizar Figurinha
```bash
curl -X PUT http://localhost:5000/figurinha/1 \
  -H "Content-Type: application/json" \
  -d '{
    "numero": "BRA 02",
    "tipo": "brilhante",
    "posicao": "Zagueiro"
  }'
```

### Deletar Figurinha
```bash
curl -X DELETE http://localhost:5000/figurinha/1
```

<p align="center">
  Figura 1: Endpoints
</p>

![endpoints](./assets/imagem1.png)

---

## Validações

Os campos `numero`, `tipo` e `posicao` são obrigatórios.

**Tipos válidos:**
- comum
- brilhante
- legends_ouro
- legends_bronze

**Posições válidas:**
- Goleiro
- Zagueiro
- Meio-campista
- Atacante

Os campos `created_at` e `updated_at` são gerados automaticamente pelo servidor. O ID também é auto-gerado pelo banco de dados.

# Conclusão
Come ssa atividade pude aprender sobre cada camada (Domain, Handler, Repository e Service) e suas funcionalidade. E como o Clean Code ajuda na organização e também na escalabilidade de um projeto.