export const MAX_NAME_LENGTH = 50;

export function filterName(input) {
  const name = input.trim();
  if (!name) throw new Error("Enter a name for this filter");
  return [...name].slice(0, MAX_NAME_LENGTH).join("");
}
