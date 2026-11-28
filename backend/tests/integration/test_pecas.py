
from decimal import Decimal


def criar_peca(
    client,
    codigo="PEC001",
    nome="Pastilha de freio",
):
    return client.post(
        "/pecas/",
        json={
            "nome": nome,
            "descricao": "Peça dianteira",
            "codigo": codigo,
            "preco": "89.90",
            "quantidade": 10,
        },
    )


def test_criar_peca(client):
    resposta = criar_peca(client)

    assert resposta.status_code == 201
    assert resposta.json()["nome"] == "Pastilha de freio"
    assert resposta.json()["codigo"] == "PEC001"
    assert Decimal(resposta.json()["preco"]) == Decimal("89.90")


def test_listar_pecas(client):
    criar_peca(client)

    resposta = client.get("/pecas/")

    assert resposta.status_code == 200
    assert len(resposta.json()) == 1


def test_buscar_peca_existente(client):
    criado = criar_peca(client)
    peca_id = criado.json()["id"]

    resposta = client.get(f"/pecas/{peca_id}")

    assert resposta.status_code == 200
    assert resposta.json()["id"] == peca_id


def test_buscar_peca_inexistente(client):
    resposta = client.get("/pecas/9999")

    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "Peça não encontrada."


def test_atualizar_peca(client):
    criado = criar_peca(client)
    peca_id = criado.json()["id"]

    resposta = client.put(
        f"/pecas/{peca_id}",
        json={"preco": "99.90"},
    )

    assert resposta.status_code == 200
    assert Decimal(resposta.json()["preco"]) == Decimal("99.90")


def test_atualizar_peca_inexistente(client):
    resposta = client.put(
        "/pecas/9999",
        json={"nome": "Nova peça"},
    )

    assert resposta.status_code == 404


def test_excluir_peca(client):
    criado = criar_peca(client)
    peca_id = criado.json()["id"]

    resposta = client.delete(f"/pecas/{peca_id}")

    assert resposta.status_code == 204

    busca = client.get(f"/pecas/{peca_id}")
    assert busca.status_code == 404


def test_excluir_peca_inexistente(client):
    resposta = client.delete("/pecas/9999")

    assert resposta.status_code == 404


def test_criar_peca_com_codigo_duplicado(client):
    criar_peca(client, codigo="PEC001")
    resposta = criar_peca(client, codigo="PEC001")

    assert resposta.status_code == 409
    assert resposta.json()["detail"] == "Código de peça já cadastrado."


def test_atualizar_peca_com_codigo_duplicado(client):
    criar_peca(client, codigo="PEC001")
    segunda = criar_peca(client, codigo="PEC002")

    segunda_id = segunda.json()["id"]

    resposta = client.put(
        f"/pecas/{segunda_id}",
        json={"codigo": "PEC001"},
    )

    assert resposta.status_code == 409
    assert resposta.json()["detail"] == "Código de peça já cadastrado."


def test_criar_peca_com_dados_invalidos(client):
    resposta = client.post(
        "/pecas/",
        json={
            "nome": "",
            "descricao": "Peça inválida",
            "codigo": "PEC003",
            "preco": "-10.00",
            "quantidade": -1,
        },
    )

    assert resposta.status_code == 422
