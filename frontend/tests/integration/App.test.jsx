
import { cleanup, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import App from "../../src/App";
import { api } from "../../src/services/api";

vi.mock("../../src/services/api", () => ({
  api: {
    list: vi.fn(),
    create: vi.fn(),
    update: vi.fn(),
    remove: vi.fn(),
  },
}));

describe("App", () => {
  beforeEach(() => {
    vi.clearAllMocks();
    api.list.mockResolvedValue([]);
  });

  afterEach(() => {
    cleanup();
  });

  it("exibe o módulo de clientes inicialmente", async () => {
    render(<App />);

    expect(
      await screen.findByText("Novo cadastro"),
    ).toBeInTheDocument();

    expect(api.list).toHaveBeenCalledWith("/clientes/");
  });

  it("permite navegar entre os módulos", async () => {
    const user = userEvent.setup();

    render(<App />);

    await screen.findByText("Novo cadastro");

    const vehicleButtons = await screen.findAllByRole("button", {
      name: /veículos/i,
    });

    await user.click(vehicleButtons[0]);

    expect(api.list).toHaveBeenCalledWith("/veiculos/");

    const partButtons = await screen.findAllByRole("button", {
      name: /peças/i,
    });

    await user.click(partButtons[0]);

    expect(api.list).toHaveBeenCalledWith("/pecas/");
  });
});
