const tbody = document.querySelector('#taskTable tbody');
const resultBody = document.querySelector('#resultTable tbody');
const summaryCards = document.querySelector('#summaryCards');

function taskRow(task = {}) {
  const tr = document.createElement('tr');
  const fields = [
    ['name', 'text', task.name || 'New Task'],
    ['priority', 'number', task.priority || 3],
    ['deadline', 'number', task.deadline || 8],
    ['duration', 'number', task.duration || 1],
    ['profit', 'number', task.profit || 50],
    ['skill', 'text', task.skill || 'general'],
    ['resource', 'text', task.resource || 'worker'],
    ['dependencies', 'text', task.dependencies || ''],
  ];
  fields.forEach(([key, type, value]) => {
    const td = document.createElement('td');
    const input = document.createElement('input');
    input.dataset.key = key;
    input.type = type;
    input.value = value;
    if (['priority', 'deadline', 'duration', 'profit'].includes(key)) input.min = key === 'priority' ? 1 : 0;
    if (key === 'priority') input.max = 5;
    td.appendChild(input);
    tr.appendChild(td);
  });
  const td = document.createElement('td');
  const btn = document.createElement('button');
  btn.textContent = '×';
  btn.className = 'remove';
  btn.onclick = () => tr.remove();
  td.appendChild(btn);
  tr.appendChild(td);
  tbody.appendChild(tr);
}

function readTasks() {
  return [...tbody.querySelectorAll('tr')].map(row => {
    const obj = {};
    row.querySelectorAll('input').forEach(input => {
      obj[input.dataset.key] = ['priority', 'deadline', 'duration', 'profit'].includes(input.dataset.key)
        ? Number(input.value)
        : input.value;
    });
    return obj;
  });
}

async function loadSample() {
  const res = await fetch('/api/sample');
  const tasks = await res.json();
  tbody.innerHTML = '';
  tasks.forEach(taskRow);
}

async function runScheduler() {
  const payload = {
    tasks: readTasks(),
    algorithm: document.querySelector('#algorithm').value,
    working_hours: Number(document.querySelector('#workingHours').value)
  };
  const res = await fetch('/api/schedule', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  const data = await res.json();
  if (!res.ok) {
    alert(data.error || 'Unable to schedule tasks');
    return;
  }
  renderSummary(data.summary);
  renderResults(data.timeline);
  renderChart(data.timeline);
}

function renderSummary(summary) {
  summaryCards.innerHTML = '';
  Object.entries(summary).forEach(([key, value]) => {
    const div = document.createElement('div');
    div.className = 'summary-card';
    div.innerHTML = `<span>${key.replaceAll('_', ' ')}</span><strong>${value}</strong>`;
    summaryCards.appendChild(div);
  });
}

function renderResults(rows) {
  resultBody.innerHTML = '';
  rows.forEach((row, index) => {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${index + 1}</td>
      <td>${row.name}</td>
      <td>${row.start}</td>
      <td>${row.finish}</td>
      <td>${row.deadline}</td>
      <td class="status-${row.status}">${row.status}</td>
      <td>${row.lateness}</td>
      <td>${row.earned_profit}</td>`;
    resultBody.appendChild(tr);
  });
}

function renderChart(rows) {
  const data = rows.map(row => ({
    x: [row.duration],
    y: [row.name],
    base: [row.start],
    type: 'bar',
    orientation: 'h',
    name: row.name,
    hovertemplate: `Task: ${row.name}<br>Start: ${row.start}<br>Finish: ${row.finish}<br>Deadline: ${row.deadline}<br>Status: ${row.status}<extra></extra>`
  }));
  Plotly.newPlot('timelineChart', data, {
    barmode: 'stack',
    paper_bgcolor: 'rgba(0,0,0,0)',
    plot_bgcolor: 'rgba(0,0,0,0)',
    font: { color: '#f7f8ff' },
    xaxis: { title: 'Time Slot / Hour' },
    yaxis: { automargin: true },
    showlegend: false,
    margin: { l: 170, r: 30, t: 20, b: 60 }
  }, { responsive: true });
}

document.querySelector('#loadSample').onclick = loadSample;
document.querySelector('#addTask').onclick = () => taskRow();
document.querySelector('#runScheduler').onclick = runScheduler;
loadSample();
