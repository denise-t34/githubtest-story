import assert from "node:assert";
import test from "node:test";
import { onKey } from "../src/search/onKey.mjs";

test("wraps and opens the highlighted result", () => {
  const opened = [];
  let state = { index: -1, results: ["a", "b"] };
  state = onKey(state, "ArrowUp");
  assert.equal(state.index, 1);
  onKey(state, "Enter", (r) => opened.push(r));
  assert.deepEqual(opened, ["b"]);
  assert.equal(onKey(state, "ArrowDown").index, 0);
});
