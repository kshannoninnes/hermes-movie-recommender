export async function getJson<T>(path: string, queryParams?: Record<string, string | number>) {
  const url = new URL(path, window.location.origin);
  if (queryParams) {
    for (const [key, value] of Object.entries(queryParams)) url.searchParams.set(key, String(value));
  }

  const response = await fetch(url.toString(), { headers: { Accept: "application/json" } });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return (await response.json()) as T;
}