
from decimal import Decimal
from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError

from app.services import peca as service


@pytest.fixture
def db():
    return MagicMock()


@pytest.fixture
def peca():
    return MagicMock(
        id=1,
        nome="Pastilha de freio",
        descricao="Pastilha dianteira",
        codigo="PEC001",
        preco=Decimal("89.90"),
        quantidade=10,
    )


def test_listar_pecas(db):
    service.listar(db)

    db.scalars.assert_called_once()


def test_buscar_peca_existente(db, peca):
    db.get.return_value = peca

    resultado = service.buscar_por_id(db, 1)

    assert resultado == peca


def test_buscar_peca_inexistente(db):
    db.get.return_value = None

    with pytest.raises(HTTPException) as erro:
        service.buscar_por_id(db, 999)

    assert erro.value.status_code == 404
    assert erro.value.detail == "Peça não encontrada."


def test_criar_peca(db, peca):
    dados = {
        "nome": "Pastilha de freio",
        "descricao": "Pastilha dianteira",
        "codigo": "PEC001",
        "preco": Decimal("89.90"),
        "quantidade": 10,
    }

    service.repository.criar = MagicMock(return_value=peca)

    resultado = service.criar(db, dados)

    assert resultado == peca
    service.repository.criar.assert_called_once_with(db, dados)


def test_criar_peca_com_codigo_duplicado(db):
    service.repository.criar = MagicMock(
        side_effect=IntegrityError("INSERT", {}, Exception())
    )

    with pytest.raises(HTTPException) as erro:
        service.criar(db, {"codigo": "PEC001"})

    assert erro.value.status_code == 409
    assert erro.value.detail == "Código de peça já cadastrado."
    db.rollback.assert_called_once()


def test_atualizar_peca(db, peca):
    service.repository.buscar_por_id = MagicMock(return_value=peca)
    service.repository.atualizar = MagicMock(return_value=peca)

    dados = {"preco": Decimal("99.90")}

    resultado = service.atualizar(db, 1, dados)

    assert resultado == peca
    service.repository.atualizar.assert_called_once_with(db, peca, dados)


def test_atualizar_peca_inexistente(db):
    service.repository.buscar_por_id = MagicMock(return_value=None)

    with pytest.raises(HTTPException) as erro:
        service.atualizar(db, 999, {"nome": "Nova peça"})

    assert erro.value.status_code == 404


def test_atualizar_peca_com_codigo_duplicado(db, peca):
    service.repository.buscar_por_id = MagicMock(return_value=peca)
    service.repository.atualizar = MagicMock(
        side_effect=IntegrityError("UPDATE", {}, Exception())
    )

    with pytest.raises(HTTPException) as erro:
        service.atualizar(db, 1, {"codigo": "PEC002"})

    assert erro.value.status_code == 409
    assert erro.value.detail == "Código de peça já cadastrado."
    db.rollback.assert_called_once()


def test_excluir_peca(db, peca):
    service.repository.buscar_por_id = MagicMock(return_value=peca)
    service.repository.excluir = MagicMock()

    service.excluir(db, 1)

    service.repository.excluir.assert_called_once_with(db, peca)


def test_excluir_peca_inexistente(db):
    service.repository.buscar_por_id = MagicMock(return_value=None)

    with pytest.raises(HTTPException) as erro:
        service.excluir(db, 999)

    assert erro.value.status_code == 404
