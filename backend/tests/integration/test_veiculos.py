
def criar_cliente(client):
    resposta = client.post(
        "/clientes/",
        json={
            "nome": "João Silva",
            "telefone": "35999999999",
            "email": "joao@email.com",
            "cpf": "12345678901",
        },
    )
    return resposta.json()["id"]


def criar_veiculo(client, cliente_id, placa="ABC1234"):
    return client.post(
        "/veiculos/",
        json={
            "cliente_id": cliente_id,
            "marca": "Fiat",
            "modelo": "Uno",
            "ano": 2015,
            "placa": placa,
        },
    )


def test_criar_veiculo(client):
    cliente_id = criar_cliente(client)

    resposta = criar_veiculo(client, cliente_id)

    assert resposta.status_code == 201
    assert resposta.json()["marca"] == "Fiat"
    assert resposta.json()["modelo"] == "Uno"
    assert resposta.json()["cliente_id"] == cliente_id


def test_listar_veiculos(client):
    cliente_id = criar_cliente(client)
    criar_veiculo(client, cliente_id)

    resposta = client.get("/veiculos/")

    assert resposta.status_code == 200
    assert len(resposta.json()) == 1


def test_buscar_veiculo_existente(client):
    cliente_id = criar_cliente(client)
    criado = criar_veiculo(client, cliente_id)

    veiculo_id = criado.json()["id"]
    resposta = client.get(f"/veiculos/{veiculo_id}")

    assert resposta.status_code == 200
    assert resposta.json()["id"] == veiculo_id


def test_buscar_veiculo_inexistente(client):
    resposta = client.get("/veiculos/9999")

    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "Veículo não encontrado."


def test_atualizar_veiculo(client):
    cliente_id = criar_cliente(client)
    criado = criar_veiculo(client, cliente_id)

    veiculo_id = criado.json()["id"]

    resposta = client.put(
        f"/veiculos/{veiculo_id}",
        json={"modelo": "Argo"},
    )

    assert resposta.status_code == 200
    assert resposta.json()["modelo"] == "Argo"


def test_atualizar_veiculo_inexistente(client):
    resposta = client.put(
        "/veiculos/9999",
        json={"modelo": "Argo"},
    )

    assert resposta.status_code == 404


def test_excluir_veiculo(client):
    cliente_id = criar_cliente(client)
    criado = criar_veiculo(client, cliente_id)

    veiculo_id = criado.json()["id"]
    resposta = client.delete(f"/veiculos/{veiculo_id}")

    assert resposta.status_code == 204

    busca = client.get(f"/veiculos/{veiculo_id}")
    assert busca.status_code == 404


def test_excluir_veiculo_inexistente(client):
    resposta = client.delete("/veiculos/9999")

    assert resposta.status_code == 404


def test_criar_veiculo_com_cliente_inexistente(client):
    resposta = criar_veiculo(client, cliente_id=9999)

    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "Cliente não encontrado."


def test_atualizar_veiculo_com_cliente_inexistente(client):
    cliente_id = criar_cliente(client)
    criado = criar_veiculo(client, cliente_id)

    veiculo_id = criado.json()["id"]

    resposta = client.put(
        f"/veiculos/{veiculo_id}",
        json={"cliente_id": 9999},
    )

    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "Cliente não encontrado."


def test_criar_veiculo_com_placa_duplicada(client):
    cliente_id = criar_cliente(client)

    criar_veiculo(client, cliente_id, placa="ABC1234")
    resposta = criar_veiculo(client, cliente_id, placa="ABC1234")

    assert resposta.status_code == 409
    assert resposta.json()["detail"] == "Placa já cadastrada."


def test_criar_veiculclearo_com_dados_invalidos(client):
    cliente_id = criar_cliente(client)

    resposta = client.post(
        "/veiculos/",
        json={
            "cliente_id": cliente_id,
            "marca": "",
            "modelo": "Uno",
            "ano": 2015,
            "placa": "ABC1234",
        },
    )

    assert resposta.status_code == 422
