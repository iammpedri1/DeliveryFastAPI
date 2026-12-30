from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

TamanhoPizza = Literal["PEQUENO", "MEDIO", "GRANDE"]
StatusPedido = Literal["PENDENTE", "EM_PREPARO", "SAIU_PARA_ENTREGA", "FINALIZADO", "CANCELADO"]


def _texto_limpo(valor):
    if not isinstance(valor, str) or len(valor.strip()) < 2:
        raise ValueError("Informe pelo menos 2 caracteres")
    return valor.strip()


class UsuarioCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    email: EmailStr
    senha: str = Field(min_length=8, max_length=128)

    _limpar_nome = field_validator("nome", mode="before")(_texto_limpo)


class UsuarioResponse(BaseModel):
    id: int
    nome: str
    email: EmailStr
    ativo: bool
    admin: bool
    model_config = ConfigDict(from_attributes=True)


class LoginSchema(BaseModel):
    email: EmailStr
    senha: str = Field(min_length=1, max_length=128)


class TokenResponse(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"


class PedidoResponse(BaseModel):
    id: int
    status: str
    usuario: int
    preco: float
    model_config = ConfigDict(from_attributes=True)


class ItemPedidoCreate(BaseModel):
    quantidade: int = Field(gt=0, le=50)
    sabor: str = Field(min_length=2, max_length=100)
    tamanho: TamanhoPizza

    _limpar_sabor = field_validator("sabor", mode="before")(_texto_limpo)


class CheckoutCreate(BaseModel):
    itens: list[ItemPedidoCreate] = Field(min_length=1, max_length=30)


class ItemPedidoResponse(BaseModel):
    id: int
    quantidade: int
    sabor: str
    tamanho: str
    preco_unitario: float
    pedido: int
    model_config = ConfigDict(from_attributes=True)


class PedidoDetalheResponse(PedidoResponse):
    itens: list[ItemPedidoResponse]


class StatusPedidoUpdate(BaseModel):
    status: StatusPedido


class NotificacaoResponse(BaseModel):
    id: int
    pedido: int | None
    mensagem: str
    lida: bool
    criada_em: datetime
    model_config = ConfigDict(from_attributes=True)


class PizzaCreate(BaseModel):
    sabor: str = Field(min_length=2, max_length=100)
    preco_pequeno: float = Field(gt=0)
    preco_medio: float = Field(gt=0)
    preco_grande: float = Field(gt=0)

    _limpar_sabor = field_validator("sabor", mode="before")(_texto_limpo)


class PizzaUpdate(BaseModel):
    sabor: str | None = Field(default=None, min_length=2, max_length=100)
    preco_pequeno: float | None = Field(default=None, gt=0)
    preco_medio: float | None = Field(default=None, gt=0)
    preco_grande: float | None = Field(default=None, gt=0)

    _limpar_sabor = field_validator("sabor", mode="before")(_texto_limpo)

    @field_validator("preco_pequeno", "preco_medio", "preco_grande", mode="before")
    @classmethod
    def _preco_nao_nulo(cls, valor):
        if valor is None:
            raise ValueError("Informe um preço")
        return valor


class PizzaResponse(BaseModel):
    id: int
    sabor: str
    preco_pequeno: float
    preco_medio: float
    preco_grande: float
    model_config = ConfigDict(from_attributes=True)
