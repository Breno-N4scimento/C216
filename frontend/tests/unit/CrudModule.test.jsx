
import { cleanup, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import {
    afterEach,
    beforeEach,
    describe,
    expect,
    it,
    vi,
} from "vitest";

import { CrudModule } from "../../src/components/CrudModule";
import { api } from "../../src/services/api";

vi.mock("../../src/services/api", () => ({
    api: {
        list: vi.fn(),
        create: vi.fn(),
        update: vi.fn(),
        remove: vi.fn(),
    },
}));

describe("CrudModule", () => {
    beforeEach(() => {
        vi.clearAllMocks();
    });

    afterEach(() => {
        cleanup();
    });

    const fields = [
        { name: "nome", label: "Nome" },
        { name: "telefone", label: "Telefone" },
    ];

    const columns = [
        { name: "nome", label: "Nome" },
        { name: "telefone", label: "Telefone" },
    ];

    const renderModule = () =>
        render(
            <CrudModule
                title="Clientes"
                endpoint="/clientes/"
                fields={fields}
                columns={columns}
            />,
        );

    it("carrega e exibe os registros da API", async () => {
        api.list.mockResolvedValue([
            {
                id: 1,
                nome: "João da Silva",
                telefone: "35999999999",
                email: "joao@email.com",
                cpf: "12345678900",
            },
        ]);

        renderModule();

        expect(await screen.findByText("João da Silva")).toBeInTheDocument();
        expect(screen.getByText("35999999999")).toBeInTheDocument();

        expect(api.list).toHaveBeenCalledWith("/clientes/");
    });

    it("cadastra um novo registro", async () => {
        const user = userEvent.setup();

        api.list
            .mockResolvedValueOnce([])
            .mockResolvedValueOnce([
                {
                    id: 1,
                    nome: "Maria Silva",
                    telefone: "35988888888",
                },
            ]);

        api.create.mockResolvedValue({ id: 1 });

        renderModule();

        const form = screen
            .getByRole("button", { name: "Cadastrar" })
            .closest("form");

        await user.type(within(form).getByLabelText("Nome"), "Maria Silva");
        await user.type(
            within(form).getByLabelText("Telefone"),
            "35988888888",
        );

        await user.click(screen.getByRole("button", { name: "Cadastrar" }));

        expect(api.create).toHaveBeenCalledWith("/clientes/", {
            nome: "Maria Silva",
            telefone: "35988888888",
        });

        expect(await screen.findByText("Maria Silva")).toBeInTheDocument();
    });

    it("edita um registro existente", async () => {
        const user = userEvent.setup();

        api.list
            .mockResolvedValueOnce([
                {
                    id: 1,
                    nome: "João Silva",
                    telefone: "35999999999",
                },
            ])
            .mockResolvedValueOnce([
                {
                    id: 1,
                    nome: "João Atualizado",
                    telefone: "35988888888",
                },
            ]);

        api.update.mockResolvedValue({ id: 1 });

        renderModule();

        await screen.findByText("João Silva");

        await user.click(screen.getByRole("button", { name: /editar/i }));

        const form = screen
            .getByRole("button", { name: "Salvar alterações" })
            .closest("form");

        const nameInput = within(form).getByLabelText("Nome");
        const phoneInput = within(form).getByLabelText("Telefone");

        await user.clear(nameInput);
        await user.type(nameInput, "João Atualizado");

        await user.clear(phoneInput);
        await user.type(phoneInput, "35988888888");

        await user.click(
            screen.getByRole("button", { name: "Salvar alterações" }),
        );

        expect(api.update).toHaveBeenCalledWith("/clientes/", 1, {
            nome: "João Atualizado",
            telefone: "35988888888",
        });

        expect(
            await screen.findByText("João Atualizado"),
        ).toBeInTheDocument();
    });
});
