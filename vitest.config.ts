import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    passWithNoTests: true,
    typecheck: {
      enabled: true,
      include: ["**/*.test-d.ts"],
      exclude: ["**/node_modules/**"],
    },
  },
});
