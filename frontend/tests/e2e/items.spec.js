import { expect, test } from "@playwright/test";

test.describe("Oficina Fácil", () => {
  test.beforeEach(async ({ page }) => {
    // Simula as respostas da API para os três módulos.
    await page.route("**/clientes/**", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify([]),
      });
    });

    await page.route("**/veiculos/**", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify([]),
      });
    });

    await page.route("**/pecas/**", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify([]),
      });
    });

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
});
