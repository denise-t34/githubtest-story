const KEY = "theme";

export function loadTheme(storage, systemPrefersDark) {
  const saved = storage.getItem(KEY);
  if (saved === "dark" || saved === "light") return saved;
  return systemPrefersDark ? "dark" : "light";
}

export function saveTheme(storage, theme) {
  storage.setItem(KEY, theme);
}
