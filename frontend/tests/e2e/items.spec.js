import { expect, test } from "@playwright/test";

test.describe("Oficina Fácil - E2E", () => {
  test.beforeEach(async ({ page }) => {
    await page.goto("/");
  });

  test("exibe o módulo de clientes inicialmente", async ({ page }) => {
    await expect(page.getByText("Novo cadastro")).toBeVisible();
    await expect(page.getByLabel("Nome")).toBeVisible();
    await expect(page.getByLabel("Telefone")).toBeVisible();
  });

  test("permite navegar entre os módulos", async ({ page }) => {
    await page
      .getByRole("button", { name: /veículos/i })
      .first()
      .click();

    await expect(page.getByLabel("Marca")).toBeVisible();
    await expect(page.getByLabel("Modelo")).toBeVisible();

    await page.getByRole("button", { name: /peças/i }).first().click();

    await expect(page.getByLabel("Código")).toBeVisible();
    await expect(page.getByLabel("Quantidade")).toBeVisible();
  });

  test("cadastra um cliente e confirma sua persistência", async ({ page }) => {
    const email = `e2e-${Date.now()}@teste.com`;
    const cpf = String(Date.now()).slice(-11);

    await page.getByLabel("Nome").fill("Cliente E2E");
    await page.getByLabel("Telefone").fill("35999999999");
    await page.getByLabel("E-mail").fill(email);
    await page.getByLabel("CPF").fill(cpf);

    await page.getByRole("button", { name: "Cadastrar" }).click();

    let cliente;

    try {
      // Consulta a API real para confirmar a persistência.
      await expect(page.getByText("Cliente E2E")).toBeVisible();

      const response = await page.request.get(
        "http://localhost:8001/clientes/",
      );

      expect(response.ok()).toBeTruthy();

      const clientes = await response.json();
      cliente = clientes.find((item) => item.email === email);

      expect(cliente).toBeTruthy();

      // Recarrega a página e confirma que o registro continua disponível.
      await page.reload();

      await expect(page.getByText("Cliente E2E")).toBeVisible();
      await expect(page.getByText(email)).toBeVisible();
    } finally {
      // Remove o registro criado pelo teste.
      if (cliente) {
        await page.request.delete(
          `http://localhost:8001/clientes/${cliente.id}`,
        );
      }
    }
  });
});
