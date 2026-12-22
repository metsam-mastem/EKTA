'use strict';
const api = '/api/v1';
async function refresh() {
  const healthResponse = await fetch(api + '/health');
  const health = await healthResponse.json();
  document.querySelector('#runtime').textContent = health.status + ' · API ' + health.api_version;
  const response = await fetch(api + '/workspaces');
  const data = await response.json();
  const list = document.querySelector('#items');
  list.replaceChildren();
  if (!data.items.length) {
    const item = document.createElement('li');
    item.textContent = 'No workspaces yet.';
    list.append(item);
  }
  for (const workspace of data.items) {
    const item = document.createElement('li');
    item.textContent = workspace.name + ' (' + workspace.slug + ')';
    list.append(item);
  }
}
document.querySelector('#create').addEventListener('submit', async (event) => {
  event.preventDefault();
  const status = document.querySelector('#status');
  status.textContent = 'Creating…';
  try {
    const response = await fetch(api + '/workspaces', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: document.querySelector('#name').value })
    });
    const result = await response.json();
    if (!response.ok) throw new Error((result.error && result.error.message) || 'Request failed');
    document.querySelector('#name').value = '';
    status.textContent = 'Created ' + result.slug;
    await refresh();
  } catch (error) {
    status.textContent = error.message;
  }
});
refresh().catch((error) => {
  document.querySelector('#runtime').textContent = 'Runtime unavailable: ' + error.message;
});
