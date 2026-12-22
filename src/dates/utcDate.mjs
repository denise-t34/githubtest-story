export function utcDate(year, month, day) {
  return new Date(Date.UTC(year, month - 1, day));
}
