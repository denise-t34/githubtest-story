import { moveHighlight } from "./moveHighlight.mjs";

export function onKey(state, key, open) {
  if (key === "Enter" && state.index >= 0) open(state.results[state.index]);
  return { ...state, index: moveHighlight(state.index, key, state.results.length) };
}
