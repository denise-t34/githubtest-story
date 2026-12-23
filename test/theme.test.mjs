import assert from "node:assert";
import test from "node:test";
import { loadTheme, saveTheme } from "../src/theme/preference.mjs";

test("saved theme wins over the system theme", () => {
  const data = new Map();
  const storage = { getItem: (k) => data.get(k) ?? null, setItem: (k, v) => data.set(k, v) };
  assert.equal(loadTheme(storage, true), "dark");
  saveTheme(storage, "light");
  assert.equal(loadTheme(storage, true), "light");
});
