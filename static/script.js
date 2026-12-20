// Token watcher
const tokenInput = document.getElementById('hf-token');
const tokenStatus = document.getElementById('token-status');
tokenInput.addEventListener('input', () => {
  const hasToken = tokenInput.value.trim().length > 0;
  tokenStatus.textContent = hasToken ? '✅ Token set' : '🔒 Not set';
  tokenStatus.className = hasToken ? 'active' : '';
});

// Tab switcher
function switchTab(name, el) {
  document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.getElementById('tab-' + name).classList.add('active');
  el.classList.add('active');
}

// Radio highlight
function selectRadio(idx) {
  document.querySelectorAll('.radio-option').forEach((el, i) => {
    el.classList.toggle('selected', i === idx);
  });
}

// RAG Query
async function runRAG() {
  const token = tokenInput.value.trim();
  const query = document.getElementById('rag-query').value.trim();
  const style = document.querySelector('input[name="style"]:checked').value;
  const btn = document.getElementById('rag-btn');
  const resDiv = document.getElementById('rag-result');
  const errDiv = document.getElementById('rag-error');


  if (!query) return alert('Please enter a question.');

  btn.disabled = true; btn.classList.add('loading');
  resDiv.style.display = 'none'; errDiv.style.display = 'none';

  try {
    const body = new FormData();
    body.set('query', query);
    body.set('style', style);
    body.set('token', token);
    const file = document.getElementById('document').files[0];
    if (file) body.set('document', file);
    const res = await fetch('/api/rag', {
      method: 'POST',
      body
    });
    const data = await res.json();
    if (data.error) {
      errDiv.textContent = '❌ ' + data.error;
      errDiv.style.display = 'block';
    } else {
      document.getElementById('rag-text').textContent = data.answer;
      document.getElementById('sources').textContent = data.document + '\n\n' +
        data.sources.map(s => '[P' + s.passage + '] ' + s.text).join('\n\n');
      resDiv.style.display = 'block';
    }
  } catch (e) {
    errDiv.textContent = '❌ Network error: ' + e.message;
    errDiv.style.display = 'block';
  }
  btn.disabled = false; btn.classList.remove('loading');
}

// Stable Diffusion
async function runSD() {
  const token = tokenInput.value.trim();
  const prompt = document.getElementById('sd-prompt').value.trim();
  const negative_prompt = document.getElementById('sd-neg').value.trim();
  const btn = document.getElementById('sd-btn');
  const errDiv = document.getElementById('sd-error');
  const placeholder = document.getElementById('img-placeholder');
  const output = document.getElementById('img-output');

  if (!token) return alert('Please enter your HuggingFace API token first.');
  if (!prompt) return alert('Please enter a prompt.');

  btn.disabled = true; btn.classList.add('loading');
  errDiv.style.display = 'none';
  placeholder.style.display = 'flex';
  placeholder.innerHTML = '<div class="ph-icon">⏳</div><div>Generating image… this may take 20–60s</div>';
  output.style.display = 'none';

  try {
    const res = await fetch('/api/image', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ token, prompt, negative_prompt })
    });
    const data = await res.json();
    if (data.error) {
      errDiv.textContent = '❌ ' + data.error;
      errDiv.style.display = 'block';
      placeholder.innerHTML = '<div class="ph-icon">🖼️</div><div>Your image will appear here</div>';
    } else {
      document.getElementById('sd-img').src = 'data:image/png;base64,' + data.image;
      output.style.display = 'block';
      placeholder.style.display = 'none';
    }
  } catch (e) {
    errDiv.textContent = '❌ Network error: ' + e.message;
    errDiv.style.display = 'block';
    placeholder.innerHTML = '<div class="ph-icon">🖼️</div><div>Your image will appear here</div>';
  }
  btn.disabled = false; btn.classList.remove('loading');
}
