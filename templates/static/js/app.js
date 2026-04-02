// ── API Base ────────────────────────────────────────────────────────────────
const API = {
  base: '/api',

  async get(endpoint) {
    const res = await fetch(`${this.base}${endpoint}`);
    if (!res.ok) throw new Error(await res.text());
    return res.json();
  },

  async post(endpoint, data) {
    const res = await fetch(`${this.base}${endpoint}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCookie('csrftoken') },
      body: JSON.stringify(data),
    });
    if (!res.ok) throw new Error(await res.text());
    return res.json();
  },

  async put(endpoint, data) {
    const res = await fetch(`${this.base}${endpoint}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCookie('csrftoken') },
      body: JSON.stringify(data),
    });
    if (!res.ok) throw new Error(await res.text());
    return res.json();
  },

  async delete(endpoint) {
    const res = await fetch(`${this.base}${endpoint}`, {
      method: 'DELETE',
      headers: { 'X-CSRFToken': getCookie('csrftoken') },
    });
    if (!res.ok) throw new Error(await res.text());
    return res.status === 204 ? null : res.json();
  },
};

// ── CSRF ────────────────────────────────────────────────────────────────────
function getCookie(name) {
  let v = null;
  document.cookie.split(';').forEach(c => {
    const [k, val] = c.trim().split('=');
    if (k === name) v = decodeURIComponent(val);
  });
  return v;
}

// ── Toast ───────────────────────────────────────────────────────────────────
function toast(msg, type = 'success') {
  const container = document.getElementById('toast-container') || (() => {
    const el = document.createElement('div');
    el.id = 'toast-container';
    el.className = 'toast-container';
    document.body.appendChild(el);
    return el;
  })();

  const icons = { success: '✅', error: '❌' };
  const t = document.createElement('div');
  t.className = `toast ${type}`;
  t.innerHTML = `<span>${icons[type]}</span><span>${msg}</span>`;
  container.appendChild(t);
  setTimeout(() => t.remove(), 3500);
}

// ── Modal ───────────────────────────────────────────────────────────────────
function openModal(id) {
  document.getElementById(id).classList.add('open');
}

function closeModal(id) {
  document.getElementById(id).classList.remove('open');
  const form = document.querySelector(`#${id} form`);
  if (form) form.reset();
}

// close on overlay click
document.addEventListener('click', e => {
  if (e.target.classList.contains('modal-overlay')) {
    e.target.classList.remove('open');
  }
});

// ── Helpers ─────────────────────────────────────────────────────────────────
function initials(name) {
  return name.split(' ').slice(0, 2).map(w => w[0]).join('').toUpperCase();
}

function formatDate(str) {
  if (!str) return '—';
  const d = new Date(str);
  return d.toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' });
}

function avatarColor(name) {
  const colors = [
    'linear-gradient(135deg,#FF6B6B,#FF8E8E)',
    'linear-gradient(135deg,#4ECDC4,#60A5FA)',
    'linear-gradient(135deg,#A78BFA,#818CF8)',
    'linear-gradient(135deg,#FB923C,#FBBF24)',
    'linear-gradient(135deg,#4ADE80,#34D399)',
    'linear-gradient(135deg,#F472B6,#C084FC)',
  ];
  let hash = 0;
  for (let c of name) hash += c.charCodeAt(0);
  return colors[hash % colors.length];
}

function roleBadge(role) {
  const map = {
    teacher: 'badge-blue',
    assistant: 'badge-purple',
    nurse: 'badge-green',
    cook: 'badge-yellow',
    director: 'badge-red',
    security: 'badge-gray',
  };
  return `<span class="badge ${map[role] || 'badge-gray'}">${role.charAt(0).toUpperCase() + role.slice(1)}</span>`;
}

function statusBadge(status) {
  const map = {
    present: ['badge-green', '✓ Present'],
    absent:  ['badge-red',   '✗ Absent'],
    sick:    ['badge-yellow','🤒 Sick'],
    vacation:['badge-blue',  '🏖 Vacation'],
  };
  const [cls, label] = map[status] || ['badge-gray', status];
  return `<span class="badge ${cls}">${label}</span>`;
}

// ── Set active nav ───────────────────────────────────────────────────────────
document.querySelectorAll('.nav-item').forEach(item => {
  if (item.getAttribute('href') === window.location.pathname) {
    item.classList.add('active');
  }
});

// ── Set topbar date ──────────────────────────────────────────────────────────
const dateEl = document.getElementById('topbar-date');
if (dateEl) {
  dateEl.textContent = new Date().toLocaleDateString('en-GB', {
    weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'
  });
}
