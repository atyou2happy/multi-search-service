const API_BASE = '';

export async function searchAPI(query, engines = ['duckduckgo']) {
  const params = new URLSearchParams({ q: query, engines: engines.join(',') });
  const res = await fetch(`${API_BASE}/api/search?${params}`);
  if (!res.ok) throw new Error(`Search failed: ${res.status}`);
  return res.json();
}

export async function getEngines() {
  const res = await fetch(`${API_BASE}/api/engines`);
  return res.json();
}
