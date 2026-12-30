# Forno & Folha

[![Licença: MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue.svg)](LICENSE)

Site de delivery de pizza: cardápio, sacola e pedido pela página.

## Demonstração

![Demonstração do projeto](docs/demo.svg)

## Funcionalidades

- Cardápio com sabores e preço de cada tamanho
- Cadastro e login de cliente
- Sacola e pedido com total calculado
- Lista de pedidos da conta, com cancelamento enquanto pendente
- Aviso ao cliente quando o pedido muda de etapa

## Como executar

Precisa do Python 3 com `pip` e `venv`; as dependências são instaladas no bloco abaixo.

```bash
git clone https://github.com/iammpedri1/DeliveryFastAPI.git
cd DeliveryFastAPI
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Depois abra http://localhost:8000 no navegador.

## Uso

Uma cliente fictícia, a Ana, coloca uma Margherita média na sacola, finaliza o pedido e o acompanha na página de pedidos da conta, onde pode cancelá-lo enquanto estiver pendente.

## Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE).
