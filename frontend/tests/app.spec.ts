import { expect, test } from "@playwright/test";

test("loads the M1 application page", async ({ page }) => {
  await page.goto("/");
  await expect(page).toHaveTitle("AI Factory M1 Test App");
  await expect(
    page.getByRole("heading", { name: "AI Factory M1 Test App" }),
  ).toBeVisible();
});
