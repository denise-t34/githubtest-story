export function toggle(selected, id) {
  const next = new Set(selected);
  if (!next.delete(id)) next.add(id);
  return next;
}

export function archivable(orders, selected) {
  return orders.filter((o) => selected.has(o.id) && o.status === "completed").map((o) => o.id);
}
