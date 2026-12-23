import assert from "node:assert";
import test from "node:test";
import { orderTime } from "../src/dates/orderTime.mjs";

test("shows local time and zone", () => {
  const text = orderTime("2026-12-18T20:30:00Z", "America/Los_Angeles");
  assert.match(text, /12:30/);
  assert.match(text, /PST/);
});
