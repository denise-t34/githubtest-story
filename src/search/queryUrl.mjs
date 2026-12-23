const MAX_LENGTH = 100;

export function queryUrl(query) {
  const short = [...query.trim()].slice(0, MAX_LENGTH).join("");
  return `/search?q=${encodeURIComponent(short)}`;
}
