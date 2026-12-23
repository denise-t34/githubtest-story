import assert from "node:assert";
import test from "node:test";
import { toDateString } from "../src/dates/toDateString.mjs";

test("keeps the local day", () => {
  assert.equal(toDateString(new Date(2026, 11, 18, 0, 0)), "2026-12-18");
  assert.equal(toDateString(new Date(2026, 11, 18, 23, 59)), "2026-12-18");
});
