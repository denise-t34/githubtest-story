import assert from "node:assert";
import test from "node:test";
import { queryUrl } from "../src/search/queryUrl.mjs";

test("keeps emoji whole when shortening", () => {
  const url = queryUrl("a".repeat(99) + "\u{1F4E6}\u{1F4E6}");
  assert.ok(decodeURIComponent(url).endsWith("a\u{1F4E6}"));
});
