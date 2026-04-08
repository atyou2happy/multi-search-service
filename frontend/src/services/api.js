const API_BASE = '/api';

export async function search(query, engines = ['duckduckgo']) {
  const params = new URLSearchParams({
    q: query,
    engines: engines.join(','),
  });
  const resp = await fetch(`${API_BASE}/search?${params}`);
  if (!resp.ok) throw new Error(`Search failed: ${resp.statusText}`);
  return resp.json();
}

export async function getHistory(limit = 20) {
  const resp = await fetch(`${API_BASE}/history?limit=${limit}`);
  if (!resp.ok) throw new Error(`History failed: ${resp.statusText}`);
  return resp.json();
}

export async function getEngines() {
  const resp = await fetch(`${API_BASE}/engines`);
  if (!resp.ok) throw new Error(`Engines failed: ${resp.statusText}`);
  return resp.json();
}
