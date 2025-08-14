async function fetchJSON(url, opts) {
  const r = await fetch(url, opts);
  if (!r.ok) throw new Error((await r.json()).error || r.statusText);
  return r.json();
}

const $ = (sel) => document.querySelector(sel);
const sitesEl = $("#sites");
const tmpl = $("#site-item");

async function loadSites(q="") {
  sitesEl.innerHTML = "<li>Loading...</li>";
  try {
    const data = await fetchJSON(`/api/passwords${q ? `?search=${encodeURIComponent(q)}` : ""}`);
    sitesEl.innerHTML = "";
    if (!data.sites.length) sitesEl.innerHTML = "<li>No results</li>";
    data.sites.forEach(s => addSiteRow(s));
  } catch (e) {
    sitesEl.innerHTML = `<li class="error">${e.message}</li>`;
  }
}

function addSiteRow(site) {
  const node = tmpl.content.cloneNode(true);
  node.querySelector(".site-name").textContent = site;
  node.querySelector(".view").addEventListener("click", async () => {
    try {
      const data = await fetchJSON(`/api/passwords/${encodeURIComponent(site)}`);
      alert(`Password for ${data.site}:\n${data.password}`);
    } catch (e) { alert(e.message); }
  });
  node.querySelector(".copy").addEventListener("click", async () => {
    try {
      const data = await fetchJSON(`/api/passwords/${encodeURIComponent(site)}`);
      await navigator.clipboard.writeText(data.password);
      alert("Copied to clipboard");
    } catch (e) { alert(e.message); }
  });
  node.querySelector(".edit").addEventListener("click", async () => {
    $("#site").value = site;
    $("#password").focus();
  });
  node.querySelector(".del").addEventListener("click", async () => {
    if (!confirm(`Delete password for ${site}?`)) return;
    try {
      await fetchJSON(`/api/passwords/${encodeURIComponent(site)}`, { method: "DELETE" });
      loadSites($("#search").value.trim());
    } catch (e) { alert(e.message); }
  });
  sitesEl.appendChild(node);
}

$("#btn-refresh").addEventListener("click", () => loadSites($("#search").value.trim()));
$("#btn-search").addEventListener("click", () => loadSites($("#search").value.trim()));

$("#btn-generate").addEventListener("click", async () => {
  const length = 16;
  try {
    const data = await fetchJSON(`/api/generate?length=${length}`);
    $("#password").value = data.password;
  } catch (e) { alert(e.message); }
});

$("#btn-save").addEventListener("click", async () => {
  const site = $("#site").value.trim();
  const password = $("#password").value;
  if (!site || !password) { alert("Site and password are required"); return; }

  
  try {
    await fetchJSON("/api/passwords", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ site, password })
    });
  } catch (e) {
    await fetchJSON(`/api/passwords/${encodeURIComponent(site)}`, {
      method: "PUT",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ password })
    });
  }
  $("#password").value = "";
  loadSites($("#search").value.trim());
});

$("#btn-clear").addEventListener("click", () => { $("#site").value = ""; $("#password").value = ""; });

window.addEventListener("DOMContentLoaded", () => loadSites());
