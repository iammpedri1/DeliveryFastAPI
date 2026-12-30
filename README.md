# Forno & Folha

[![Licença MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Site de delivery de pizza: cardápio, sacola e pedido pela página.

Status: projeto de estudo, para rodar localmente.

## Demonstração

![Demonstração do projeto](docs/demo.svg)

## Funcionalidades

- Cardápio com sabores e preço de cada tamanho
- Cadastro e login de cliente
- Sacola e pedido com total calculado
- Lista de pedidos da conta, com cancelamento enquanto pendente
- Aviso ao cliente quando o status do pedido muda

## Pré-requisitos

- Git
- Python 3 com `pip` e `venv` — o projeto não fixa uma versão mínima do Python nem das dependências; os pacotes estão listados em `requirements.txt`

## Como executar

```bash
git clone https://github.com/iammpedri1/DeliveryFastAPI.git
cd DeliveryFastAPI
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Depois abra http://localhost:8000 no navegador.

Para rodar localmente, nenhuma variável de ambiente é obrigatória. Se quiser ajustar a configuração, copie `.env.example` para `.env` e altere os valores de `APP_ENV`, `SECRET_KEY`, `ACCESS_TOKEN_EXPIRE_MINUTES`, `DATABASE_URL` e `CORS_ORIGINS`. Em produção, defina uma `SECRET_KEY` própria e longa.

## Uso

Abra o cardápio, adicione uma pizza à sacola — por exemplo, uma Margherita média —, crie uma conta e finalize o pedido. Ele aparece na página de pedidos da conta, onde pode ser acompanhado ou cancelado enquanto estiver pendente.

## Verificação

Para conferir o fluxo principal sem subir o site:

```bash
python scripts/check_api.py
```

## Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE).
