import assert from "node:assert";
import test from "node:test";
import { archivable, toggle } from "../src/orders/bulkArchive.mjs";

test("archives only selected, completed orders", () => {
  const orders = [{ id: 1, status: "completed" }, { id: 2, status: "open" }, { id: 3, status: "completed" }];
  const selected = toggle(toggle(new Set(), 1), 2);
  assert.deepEqual(archivable(orders, selected), [1]);
  assert.equal(toggle(selected, 1).has(1), false);
});
