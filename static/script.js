async function postData(url, data) {
  const response = await fetch(url, {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(data)});
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || "Something went wrong.");
  return result;
}
function showError(target, error) { document.getElementById(target).innerHTML = `<p class="error">${escapeHtml(error.message)}</p>`; }
function escapeHtml(value) { return String(value).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c])); }

async function runPageReplacement() {
  const target = "pageResults";
  try {
    const r = await postData("/api/page-replacement", {
      pages:document.getElementById("pagesInput").value,
      frames:document.getElementById("framesInput").value,
      algorithm:document.getElementById("pageAlgorithm").value
    });
    const rows = r.history.map(row => `<tr><td>${row.step}</td><td>${row.page}</td><td>${row.frames.join(", ")}</td><td class="${row.status.toLowerCase()}">${row.status}</td></tr>`).join("");
    document.getElementById(target).innerHTML = `
      <h3>${r.algorithm} results</h3>
      <div class="stats">
        <div class="stat"><small>Page faults</small><strong>${r.page_faults}</strong></div>
        <div class="stat"><small>Page hits</small><strong>${r.page_hits}</strong></div>
        <div class="stat"><small>Hit ratio</small><strong>${r.hit_ratio}%</strong></div>
      </div>
      <div class="table-wrap"><table><thead><tr><th>Step</th><th>Page requested</th><th>Frames after request</th><th>Result</th></tr></thead><tbody>${rows}</tbody></table></div>`;
  } catch (e) { showError(target,e); }
}
async function runDiskScheduling() {
  const target = "diskResults";
  try {
    const r = await postData("/api/disk-scheduling", {
      queue:document.getElementById("queueInput").value,
      head:document.getElementById("headInput").value,
      max_cylinder:document.getElementById("maxCylinder").value,
      algorithm:document.getElementById("diskAlgorithm").value,
      direction:document.getElementById("direction").value
    });
    document.getElementById(target).innerHTML = `
      <h3>${r.algorithm} results</h3>
      <div class="stats">
        <div class="stat"><small>Total head movement</small><strong>${r.total_head_movement}</strong></div>
        <div class="stat"><small>Requests handled</small><strong>${r.order.length}</strong></div>
        <div class="stat"><small>Average movement / request</small><strong>${r.average_movement}</strong></div>
      </div>
      <p><b>Request service order</b></p><div class="sequence">${r.order.join(" → ")}</div>
      <p><b>Head movement path (including initial head)</b></p><div class="sequence">${r.movement_path.join(" → ")}</div>`;
  } catch (e) { showError(target,e); }
}
