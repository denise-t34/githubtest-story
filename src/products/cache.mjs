const TTL = 10 * 60 * 1000;

export function readCache(storage, now) {
  const entry = JSON.parse(storage.getItem("products") ?? "null");
  return entry && now - entry.savedAt < TTL ? entry.products : null;
}

export function writeCache(storage, products, now) {
  storage.setItem("products", JSON.stringify({ products, savedAt: now }));
}
