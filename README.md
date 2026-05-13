# Sistema de Gerenciamento de Hotéis - Microsserviços

## Sobre o Projeto
Este projeto foi desenvolvido como Atividade Prática da disciplina de Sistemas Operacionais. O objetivo principal é demonstrar a criação de uma aplicação distribuída simulando um ambiente real de microsserviços através da utilização de containers Docker.

O tema escolhido foi um **Sistema de Hotel**, que atende rigorosamente aos requisitos obrigatórios propostos:
- Mínimo de 5 containers (2 bancos de dados e 3 aplicações Python).
- Comunicação entre containers na mesma rede Docker.
- Persistência de dados utilizando volumes.

## Arquitetura e Tecnologias
O ambiente foi orquestrado utilizando **Docker Compose** e é composto pelos seguintes serviços:

### Bancos de Dados
- **PostgreSQL (`postgres-db`)**: Responsável por armazenar os dados relacionais dos hóspedes (Porta 5432).
- **MongoDB (`mongo-db`)**: Responsável por armazenar os dados não relacionais dos quartos (Porta 27017).

### APIs Python (Flask)
- **`api-hospedes`** (Porta 5000): Gerencia o cadastro e consulta de hóspedes. Conecta-se diretamente ao PostgreSQL.
- **`api-quartos`** (Porta 5001): Gerencia o cadastro e consulta de quartos. Conecta-se diretamente ao MongoDB.
- **`api-reservas`** (Porta 5002): Gerencia as reservas, comunicando-se internamente de forma síncrona com a `api-hospedes` e `api-quartos` (via requisições HTTP) para validar as informações antes de confirmar e registrar a reserva.

## Pré-requisitos
- [Docker](https://www.docker.com/)
- [Docker Compose](https://docs.docker.com/compose/)

## Como Executar o Projeto

1. Clone este repositório ou acesse a pasta raiz onde o arquivo `docker-compose.yml` está localizado.
2. No terminal, execute o comando para construir e subir as imagens e os containers:
```bash
   docker-compose up --build
```
3. Aguarde alguns segundos para que os bancos de dados sejam inicializados completamente (A `api-hospedes` possui um tempo de espera automático (`time.sleep(10)`) para aguardar o startup do PostgreSQL).

## Endpoints Disponíveis

### API Hóspedes (http://localhost:5000)
- `POST /hospedes`: Cadastra um novo hóspede. 
  - Corpo da requisição: `{"nome": "João", "telefone": "1199999999"}`
- `GET /hospedes`: Retorna a lista de hóspedes cadastrados.
- `GET /health`: Status de vida da API.

### API Quartos (http://localhost:5001)
- `POST /quartos`: Cadastra um novo quarto.
  - Corpo da requisição: `{"numero": 101, "tipo": "Casal"}`
- `GET /quartos`: Retorna a lista completa de quartos.

### API Reservas (http://localhost:5002)
- `POST /reservas`: Cria uma reserva verificando a integridade (se o hóspede e o quarto existem nas respectivas APIs).
  - Corpo da requisição: `{"hospede_id": 1, "quarto_numero": 101}`
- `GET /reservas`: Lista as reservas realizadas com sucesso.
- `GET /health`: Status de vida da API.

## Estrutura de Pastas
```text
projeto/
├── api-hospedes/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── api-quartos/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── api-reservas/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
└── docker-compose.yml
```
## Integrantes
Artur C.
Higor R.
Micaelli S.