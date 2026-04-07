# FastAPI + MongoDB CRUD (Cars)

Este projeto é uma aplicação backend que implementa um CRUD (Create, Read, Update, Delete) para a entidade **Car** (Carros), utilizando o framework **FastAPI** e o banco de dados NoSQL **MongoDB**. A aplicação é totalmente containerizada utilizando **Docker**.

## O que foi feito

Foi desenvolvida uma estrutura completa para gerenciar carros, seguindo os requisitos de ter pelo menos 4 atributos (excluindo usuários e produtos).

### Entidade: Car (Carro)
- **brand** (marca): String
- **model** (modelo): String
- **year** (ano): Integer
- **color** (cor): String

### Arquitetura do Projeto
O projeto segue uma organização modular:
- **`schemas/`**: Definição dos modelos de dados (Pydantic).
- **`repositories/`**: Camada de persistência que interage diretamente com o MongoDB.
- **`services/`**: Camada de lógica de negócio e formatação de dados.
- **`routers/`**: Definição dos endpoints da API.
- **`tests/`**: Suite de testes automatizados.
- **`database.py`**: Configuração da conexão com o banco de dados.
- **`requirements.txt`**: Gerenciamento de dependências.
- **`Dockerfile` & `docker-compose.yaml`**: Configurações para rodar a aplicação em containers.

## Tecnologias Utilizadas
- **Python 3.11**
- **FastAPI**
- **MongoDB** (via PyMongo)
- **Docker** e **Docker Compose**
- **Pydantic** (Validação de dados)
- **Pytest** e **HTTPX** (Testes automatizados)

---

## Como Rodar o Projeto

Para executar a aplicação, você só precisa ter o Docker e o Docker Compose instalados em sua máquina.

1.  Clone o repositório ou navegue até a pasta do projeto.
2.  No terminal, execute o seguinte comando:
    ```bash
    docker-compose up --build
    ```
3.  Aguarde até que os containers subam. A aplicação estará disponível em `http://localhost:8000`.

---

## Como Testar a API

### 1. Documentação Interativa (Swagger UI)
A forma mais fácil de testar todos os endpoints é através da documentação automática do FastAPI:
- Acesse: **[http://localhost:8000/docs](http://localhost:8000/docs)**

### 2. Endpoints Disponíveis

#### **Cars CRUD**
- **GET `/cars/`**: Lista todos os carros cadastrados.
- **POST `/cars/`**: Cadastra um novo carro.
    - Exemplo de JSON:
      ```json
      {
        "brand": "Toyota",
        "model": "Corolla",
        "year": 2024,
        "color": "Prata"
      }
      ```
- **GET `/cars/{car_id}`**: Busca os detalhes de um carro específico pelo ID.
- **PUT `/cars/{car_id}`**: Atualiza os dados de um carro existente.
- **DELETE `/cars/{car_id}`**: Remove um carro do sistema.

### 3. Teste via cURL (Exemplo)
Se preferir testar via terminal:

**Criar um carro:**
```bash
curl -X POST "http://localhost:8000/cars/" -H "Content-Type: application/json" -d "{\"brand\": \"Honda\", \"model\": \"Civic\", \"year\": 2023, \"color\": \"Preto\"}"
```

**Listar carros:**
```bash
curl -X GET "http://localhost:8000/cars/"
```

### 4. Testes Automatizados (Pytest)
Você pode rodar a suite de testes automatizados diretamente dentro do container da aplicação:

**Executar todos os testes:**
```bash
docker exec -e PYTHONPATH=. app-app-1 pytest -v tests/
```

Os testes cobrem a listagem e criação de carros, validando a integração entre FastAPI e MongoDB.

---

## Observações
- O MongoDB está rodando no container e expondo a porta `27018` no host para evitar conflitos com outras instâncias locais.
- A aplicação FastAPI roda na porta `8000`.
