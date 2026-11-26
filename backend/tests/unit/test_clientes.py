
from unittest.mock import Mock, patch

import pytest
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError

from app.services import cliente as service


@pytest.fixture
def db():
    return Mock()


@pytest.fixture
def cliente_mock():
    return Mock(id=1, nome="João da Silva")


def test_listar_clientes(db):
    clientes = [Mock(id=1), Mock(id=2)]

    with patch(
        "app.services.cliente.repository.listar",
        return_value=clientes,
    ) as mock_listar:
        resultado = service.listar(db)

    assert resultado == clientes
    mock_listar.assert_called_once_with(db)


def test_buscar_cliente_por_id(db, cliente_mock):
    with patch(
        "app.services.cliente.repository.buscar_por_id",
        return_value=cliente_mock,
    ) as mock_buscar:
        resultado = service.buscar_por_id(db, 1)

    assert resultado == cliente_mock
    mock_buscar.assert_called_once_with(db, 1)


def test_buscar_cliente_inexistente(db):
    with patch(
        "app.services.cliente.repository.buscar_por_id",
        return_value=None,
    ), pytest.raises(HTTPException) as exc:
        service.buscar_por_id(db, 999)

    assert exc.value.status_code == 404
    assert exc.value.detail == "Cliente não encontrado."


def test_criar_cliente(db, cliente_mock):
    dados = {
        "nome": "João da Silva",
        "telefone": "35999998888",
        "email": "joao@email.com",
        "cpf": "12345678901",
    }

    with patch(
        "app.services.cliente.repository.criar",
        return_value=cliente_mock,
    ) as mock_criar:
        resultado = service.criar(db, dados)

    assert resultado == cliente_mock
    mock_criar.assert_called_once_with(db, dados)


def test_criar_cliente_com_dados_duplicados(db):
    erro = IntegrityError("INSERT", {}, Exception())

    with patch(
        "app.services.cliente.repository.criar",
        side_effect=erro,
    ), pytest.raises(HTTPException) as exc:
        service.criar(db, {"cpf": "12345678901"})

    assert exc.value.status_code == 409
    assert exc.value.detail == "CPF ou e-mail já cadastrado."
    db.rollback.assert_called_once()


def test_atualizar_cliente(db, cliente_mock):
    dados = {"nome": "João Atualizado"}

    with (
        patch(
            "app.services.cliente.repository.buscar_por_id",
            return_value=cliente_mock,
        ),
        patch(
            "app.services.cliente.repository.atualizar",
            return_value=cliente_mock,
        ) as mock_atualizar,
    ):
        resultado = service.atualizar(db, 1, dados)

    assert resultado == cliente_mock
    mock_atualizar.assert_called_once_with(db, cliente_mock, dados)


def test_atualizar_cliente_com_dados_duplicados(db, cliente_mock):
    erro = IntegrityError("UPDATE", {}, Exception())

    with (
        patch(
            "app.services.cliente.repository.buscar_por_id",
            return_value=cliente_mock,
        ),
        patch(
            "app.services.cliente.repository.atualizar",
            side_effect=erro,
        ),pytest.raises(HTTPException) as exc
    ):
        service.atualizar(db, 1, {"cpf": "12345678901"})

    assert exc.value.status_code == 409
    assert exc.value.detail == "CPF ou e-mail já cadastrado."
    db.rollback.assert_called_once()


def test_excluir_cliente(db, cliente_mock):
    with (
        patch(
            "app.services.cliente.repository.buscar_por_id",
            return_value=cliente_mock,
        ),
        patch(
            "app.services.cliente.repository.excluir",
        ) as mock_excluir,
    ):
        service.excluir(db, 1)

    mock_excluir.assert_called_once_with(db, cliente_mock)


def test_excluir_cliente_inexistente(db):
    with patch(
        "app.services.cliente.repository.buscar_por_id",
        return_value=None,
    ), pytest.raises(HTTPException) as exc:
        service.excluir(db, 999)

    assert exc.value.status_code == 404
    assert exc.value.detail == "Cliente não encontrado."
