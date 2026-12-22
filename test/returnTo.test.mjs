import assert from "node:assert";
import test from "node:test";
import { returnPath, signInUrl } from "../src/auth/returnTo.mjs";

test("returns to the original page", () => {
  assert.equal(returnPath(signInUrl("/orders/42?tab=items").split("?")[1]), "/orders/42?tab=items");
});

test("rejects other sites", () => {
  assert.equal(returnPath("returnTo=https://example.org"), "/");
  assert.equal(returnPath("returnTo=//example.org"), "/");
});
