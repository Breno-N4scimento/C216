from unittest.mock import Mock, patch

import pytest
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError

from app.services import veiculo as service


@pytest.fixture
def db():
    return Mock()


@pytest.fixture
def veiculo_mock():
    return Mock(id=1, marca="Toyota", modelo="Corolla", cliente_id=1)


@pytest.fixture
def cliente_mock():
    return Mock(id=1, nome="João da Silva")


def test_listar_veiculos(db):
    veiculos = [Mock(id=1), Mock(id=2)]

    with patch(
        "app.services.veiculo.repository.listar",
        return_value=veiculos,
    ) as mock_listar:
        resultado = service.listar(db)

    assert resultado == veiculos
    mock_listar.assert_called_once_with(db)


def test_buscar_veiculo_por_id(db, veiculo_mock):
    with patch(
        "app.services.veiculo.repository.buscar_por_id",
        return_value=veiculo_mock,
    ) as mock_buscar:
        resultado = service.buscar_por_id(db, 1)

    assert resultado == veiculo_mock
    mock_buscar.assert_called_once_with(db, 1)


def test_buscar_veiculo_inexistente(db):
    with patch(
        "app.services.veiculo.repository.buscar_por_id",
        return_value=None,
    ), pytest.raises(HTTPException) as exc:
        service.buscar_por_id(db, 999)

    assert exc.value.status_code == 404
    assert exc.value.detail == "Veículo não encontrado."


def test_criar_veiculo(db, cliente_mock, veiculo_mock):
    dados = {
        "cliente_id": 1,
        "marca": "Toyota",
        "modelo": "Corolla",
        "ano": 2022,
        "placa": "ABC1D23",
    }

    with (
        patch(
            "app.services.veiculo.cliente_repository.buscar_por_id",
            return_value=cliente_mock,
        ),
        patch(
            "app.services.veiculo.repository.criar",
            return_value=veiculo_mock,
        ) as mock_criar,
    ):
        resultado = service.criar(db, dados)

    assert resultado == veiculo_mock
    mock_criar.assert_called_once_with(db, dados)


def test_criar_veiculo_com_cliente_inexistente(db):
    dados = {"cliente_id": 999}

    with patch(
        "app.services.veiculo.cliente_repository.buscar_por_id",
        return_value=None,
    ), pytest.raises(HTTPException) as exc:
        service.criar(db, dados)

    assert exc.value.status_code == 404
    assert exc.value.detail == "Cliente não encontrado."


def test_criar_veiculo_com_erro_no_repository(db):
    dados = {
        "cliente_id": 1,
        "marca": "Toyota",
        "modelo": "Corolla",
        "ano": 2025,
        "placa": "ABC1234",
    }

    erro = IntegrityError("INSERT", {}, Exception())

    with (
        patch(
            "app.services.veiculo.cliente_repository.buscar_por_id",
            return_value=Mock(),
        ),
        patch(
            "app.services.veiculo.repository.criar",
            side_effect=erro,
        ),pytest.raises(HTTPException) as exc
    ):
        service.criar(db, dados)

    assert exc.value.status_code == 409
    db.rollback.assert_called_once()


def test_atualizar_veiculo(db, cliente_mock, veiculo_mock):
    dados = {
        "cliente_id": 1,
        "modelo": "Corolla Cross",
    }

    with (
        patch(
            "app.services.veiculo.repository.buscar_por_id",
            return_value=veiculo_mock,
        ),
        patch(
            "app.services.veiculo.cliente_repository.buscar_por_id",
            return_value=cliente_mock,
        ),
        patch(
            "app.services.veiculo.repository.atualizar",
            return_value=veiculo_mock,
        ) as mock_atualizar,
    ):
        resultado = service.atualizar(db, 1, dados)

    assert resultado == veiculo_mock
    mock_atualizar.assert_called_once_with(db, veiculo_mock, dados)


def test_atualizar_veiculo_com_cliente_inexistente(
    db,
    veiculo_mock,
):
    dados = {"cliente_id": 999}

    with (
        patch(
            "app.services.veiculo.repository.buscar_por_id",
            return_value=veiculo_mock,
        ),
        patch(
            "app.services.veiculo.cliente_repository.buscar_por_id",
            return_value=None,
        ),pytest.raises(HTTPException) as exc
    ):
        service.atualizar(db, 1, dados)

    assert exc.value.status_code == 404
    assert exc.value.detail == "Cliente não encontrado."


def test_atualizar_veiculo_com_erro_no_repository(
    db,
    veiculo_mock,
):
    dados = {"modelo": "Corolla Cross"}
    erro = IntegrityError("UPDATE", {}, Exception())

    with (
        patch(
            "app.services.veiculo.repository.buscar_por_id",
            return_value=veiculo_mock,
        ),
        patch(
            "app.services.veiculo.repository.atualizar",
            side_effect=erro,
        ),pytest.raises(HTTPException) as exc
    ):
        service.atualizar(db, 1, dados)

    assert exc.value.status_code == 409
    db.rollback.assert_called_once()


def test_excluir_veiculo(db, veiculo_mock):
    with (
        patch(
            "app.services.veiculo.repository.buscar_por_id",
            return_value=veiculo_mock,
        ),
        patch(
            "app.services.veiculo.repository.excluir",
        ) as mock_excluir,
    ):
        service.excluir(db, 1)

    mock_excluir.assert_called_once_with(db, veiculo_mock)


def test_excluir_veiculo_inexistente(db):
    with patch(
        "app.services.veiculo.repository.buscar_por_id",
        return_value=None,
    ), pytest.raises(HTTPException) as exc:
        service.excluir(db, 999)

    assert exc.value.status_code == 404
    assert exc.value.detail == "Veículo não encontrado."
