import assert from "node:assert";
import test from "node:test";
import { filterName } from "../src/filters/filterName.mjs";

test("trims and shortens names", () => {
  assert.equal(filterName("  Late orders "), "Late orders");
  assert.equal(filterName("x".repeat(80)).length, 50);
  assert.throws(() => filterName("  "));
});
