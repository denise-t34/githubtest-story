const ORIGIN = "https://app.example.com";

export function signInUrl(path) {
  return `/sign-in?returnTo=${encodeURIComponent(path)}`;
}

export function returnPath(search) {
  const target = new URLSearchParams(search).get("returnTo");
  if (!target || !target.startsWith("/")) return "/";
  let url;
  try {
    url = new URL(target, ORIGIN);
  } catch {
    return "/";
  }
  return url.origin === ORIGIN ? url.pathname + url.search + url.hash : "/";
}
