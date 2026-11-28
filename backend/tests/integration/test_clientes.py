
def criar_cliente(client, cpf="12345678901", email="joao@email.com"):
    return client.post(
        "/clientes/",
        json={
            "nome": "João da Silva",
            "telefone": "35999998888",
            "email": email,
            "cpf": cpf,
        },
    )


def test_criar_cliente(client):
    response = criar_cliente(client)

    assert response.status_code == 201
    assert response.json()["id"] is not None
    assert response.json()["nome"] == "João da Silva"


def test_listar_clientes(client):
    criar_cliente(client)

    response = client.get("/clientes/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_buscar_cliente_por_id(client):
    criado = criar_cliente(client).json()

    response = client.get(f"/clientes/{criado['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == criado["id"]


def test_buscar_cliente_inexistente(client):
    response = client.get("/clientes/999")

    assert response.status_code == 404


def test_atualizar_cliente(client):
    criado = criar_cliente(client).json()

    response = client.put(
        f"/clientes/{criado['id']}",
        json={"nome": "João Atualizado"},
    )

    assert response.status_code == 200
    assert response.json()["nome"] == "João Atualizado"


def test_atualizar_cliente_inexistente(client):
    response = client.put(
        "/clientes/999",
        json={"nome": "João Atualizado"},
    )

    assert response.status_code == 404


def test_excluir_cliente(client):
    criado = criar_cliente(client).json()

    response = client.delete(f"/clientes/{criado['id']}")

    assert response.status_code == 204

    consulta = client.get(f"/clientes/{criado['id']}")
    assert consulta.status_code == 404


def test_excluir_cliente_inexistente(client):
    response = client.delete("/clientes/999")

    assert response.status_code == 404


def test_criar_cliente_com_cpf_duplicado(client):
    criar_cliente(client)

    response = criar_cliente(
        client,
        cpf="12345678901",
        email="outro@email.com",
    )

    assert response.status_code == 409


def test_criar_cliente_com_email_duplicado(client):
    criar_cliente(client)

    response = criar_cliente(
        client,
        cpf="98765432100",
        email="joao@email.com",
    )

    assert response.status_code == 409


def test_criar_cliente_com_dados_invalidos(client):
    response = client.post(
        "/clientes/",
        json={
            "nome": "J",
            "telefone": "123",
            "email": "joao@email.com",
            "cpf": "123",
        },
    )

    assert response.status_code == 422
