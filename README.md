# Forno & Folha — pedidos de pizza

Aplicação de delivery com API em FastAPI e interface web. O projeto organiza cardápio, contas de clientes, pedidos e notificações de andamento, usando SQLite para persistência.

## Funcionalidades

- Navegação pelo cardápio por categoria e tamanho.
- Cadastro e autenticação de clientes.
- Criação de pedidos, histórico individual e cancelamento enquanto o pedido está pendente.
- Atualização do status do pedido e avisos para o cliente.
- Área administrativa para gerenciar cardápio e pedidos.
- Validação de acesso aos pedidos e notificações de cada conta.

## Tecnologias

FastAPI, SQLAlchemy, SQLite, Alembic e interface web. As dependências Python estão listadas em `requirements.txt`; os testes usam pytest.

## Estrutura

- `backend/`: API e persistência.
- `frontend/`: interface do cliente.
- `ai-service/`: serviço auxiliar do projeto.
- `compose.yaml`: configuração de desenvolvimento com Docker Compose, quando disponível na branch.

Consulte os arquivos de configuração do ambiente antes de iniciar os serviços e mantenha segredos fora do Git.
