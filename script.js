// SB Organics — one-page catalog
(function () {
  const TO_EMAIL = 'loren@sborganics.com';

  // ======================================================================
  // EMAIL DELIVERY — paste your Formspree endpoint URL below.
  // 1. Sign up at https://formspree.io using loren@sborganics.com
  // 2. Create a new form, copy the endpoint (looks like: https://formspree.io/f/abcd1234)
  // 3. Replace the empty string below with that URL.
  // Until this is set, the form falls back to opening the user's mail app.
  // ======================================================================
  const FORM_ENDPOINT = ''; // e.g. 'https://formspree.io/f/abcd1234'

  const state = {
    products: [],
    category: 'All',
    sort: 'name-asc',
    search: '',
    selected: [], // [{id, name, size, category, botanical}]
  };

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  async function loadProducts() {
    try {
      const res = await fetch('products.json');
      if (!res.ok) throw new Error('Failed to load products.json');
      const data = await res.json();
      state.products = data.plants || data;
    } catch (e) {
      console.error(e);
      $('#product-grid').innerHTML = '<p class="no-results">Unable to load catalog. Please refresh.</p>';
      return;
    }
    buildCategoryPills();
    render();
  }

  function buildCategoryPills() {
    const cats = ['All', ...new Set(state.products.map(p => p.category))];
    const wrap = $('#filter-pills');
    wrap.innerHTML = cats.map(c =>
      `<button class="pill${c === state.category ? ' active' : ''}" data-cat="${c}">${c}</button>`
    ).join('');
    wrap.addEventListener('click', (e) => {
      const btn = e.target.closest('.pill');
      if (!btn) return;
      state.category = btn.dataset.cat;
      $$('.pill', wrap).forEach(p => p.classList.toggle('active', p === btn));
      render();
    });
  }

  function filterAndSort() {
    let items = state.products.slice();
    if (state.category !== 'All') {
      items = items.filter(p => p.category === state.category);
    }
    if (state.search.trim()) {
      const q = state.search.trim().toLowerCase();
      items = items.filter(p =>
        p.name.toLowerCase().includes(q) ||
        p.botanical.toLowerCase().includes(q) ||
        p.category.toLowerCase().includes(q)
      );
    }
    const [field, dir] = state.sort.split('-');
    items.sort((a, b) => {
      const av = (a[field] || '').toString().toLowerCase();
      const bv = (b[field] || '').toString().toLowerCase();
      if (av < bv) return dir === 'asc' ? -1 : 1;
      if (av > bv) return dir === 'asc' ? 1 : -1;
      return 0;
    });
    return items;
  }

  function isSelected(id) {
    return state.selected.some(s => s.id === id);
  }

  function toggleSelection(p) {
    const i = state.selected.findIndex(s => s.id === p.id);
    if (i === -1) {
      state.selected.push({ id: p.id, name: p.name, size: p.size, category: p.category, botanical: p.botanical });
    } else {
      state.selected.splice(i, 1);
    }
    renderSelectionBar();
    // Refresh card states (checkbox + CTA label)
    $$('.card', $('#product-grid')).forEach(card => {
      const id = card.dataset.id;
      const selected = isSelected(id);
      card.classList.toggle('is-selected', selected);
      const cta = card.querySelector('.card-cta');
      if (cta) cta.textContent = selected ? '✓ Added to Quote' : 'Add to Quote';
      const box = card.querySelector('.card-check input');
      if (box) box.checked = selected;
    });
    renderSelectionList();
  }

  function removeFromSelection(id) {
    state.selected = state.selected.filter(s => s.id !== id);
    renderSelectionBar();
    renderSelectionList();
    // Refresh matching card if visible
    const card = $(`.card[data-id="${id}"]`, $('#product-grid'));
    if (card) {
      card.classList.remove('is-selected');
      const cta = card.querySelector('.card-cta');
      if (cta) cta.textContent = 'Add to Quote';
      const box = card.querySelector('.card-check input');
      if (box) box.checked = false;
    }
  }

  function renderSelectionBar() {
    const bar = $('#selection-bar');
    const count = state.selected.length;
    $('#selection-bar-count').textContent =
      count === 0 ? '0 plants selected'
      : count === 1 ? '1 plant selected'
      : `${count} plants selected`;
    bar.classList.toggle('show', count > 0);
    bar.setAttribute('aria-hidden', count > 0 ? 'false' : 'true');
  }

  function renderSelectionList() {
    const wrap = $('#selection-list');
    if (!state.selected.length) {
      wrap.innerHTML = '<p class="selection-empty">No plants added yet. Close this and tap <strong>Add to Quote</strong> on any plant.</p>';
      return;
    }
    wrap.innerHTML = state.selected.map(s => `
      <div class="selection-item" data-id="${escapeAttr(s.id)}">
        <div class="selection-item-text">
          <strong>${escapeHtml(s.name)}</strong>
          <span>${escapeHtml(s.size)} · ${escapeHtml(s.category)}</span>
        </div>
        <button type="button" class="selection-remove" aria-label="Remove ${escapeAttr(s.name)}" data-remove="${escapeAttr(s.id)}">&times;</button>
      </div>
    `).join('');
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }
  function escapeAttr(s) { return escapeHtml(s); }

  function cardTemplate(p) {
    const limited = p.availability && p.availability.toLowerCase() !== 'in stock';
    const availClass = limited ? 'limited' : '';
    const selected = isSelected(p.id);
    const imgTag = p.image
      ? `<img src="${p.image}" alt="${p.name}" loading="lazy" onerror="this.style.display='none'">`
      : `<div class="card-placeholder" aria-hidden="true">${p.category}</div>`;
    return `
      <article class="card${selected ? ' is-selected' : ''}" data-id="${escapeAttr(p.id)}">
        <div class="card-image">
          ${imgTag}
          <span class="card-avail ${availClass}">${p.availability || ''}</span>
          <label class="card-check" title="${selected ? 'Remove from quote' : 'Add to quote'}">
            <input type="checkbox" data-toggle="${escapeAttr(p.id)}" ${selected ? 'checked' : ''} aria-label="Add ${escapeAttr(p.name)} to quote">
            <span class="card-check-box" aria-hidden="true"></span>
          </label>
        </div>
        <div class="card-body">
          <span class="card-cat">${p.category}</span>
          <h3>${p.name}</h3>
          <p class="botanical">${p.botanical}</p>
          <p class="meta">Size: <strong>${p.size}</strong></p>
          <p class="desc">${p.description || ''}</p>
          <button class="card-cta" data-toggle="${escapeAttr(p.id)}">${selected ? '✓ Added to Quote' : 'Add to Quote'}</button>
        </div>
      </article>
    `;
  }

  function render() {
    const items = filterAndSort();
    const grid = $('#product-grid');
    const count = $('#result-count');
    count.textContent = items.length
      ? `Showing ${items.length} ${items.length === 1 ? 'plant' : 'plants'}`
      : '';
    if (!items.length) {
      grid.innerHTML = '<p class="no-results">No plants match your filters. Try a different category or search term.</p>';
      return;
    }
    grid.innerHTML = items.map(cardTemplate).join('');
  }

  // ---------- Modal ----------
  function openModal() {
    const modal = $('#quote-modal');
    renderSelectionList();
    modal.classList.add('open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.classList.add('modal-open');
    setTimeout(() => $('#fname').focus({ preventScroll: true }), 80);
  }
  function closeModal() {
    const modal = $('#quote-modal');
    modal.classList.remove('open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('modal-open');
  }

  // ---------- Email ----------
  function buildEmailBody(data) {
    const list = state.selected.length
      ? state.selected.map(s => `  • ${s.name} — ${s.size} (${s.category})`).join('\n')
      : '  (none selected)';
    return [
      `Hi Loren,`,
      ``,
      `I'd like a quote on the following from SB Organics:`,
      ``,
      list,
      ``,
      `----- My details -----`,
      `Name:       ${data.first_name || ''} ${data.last_name || ''}`.trim(),
      `Email:      ${data.email || ''}`,
      `Phone:      ${data.phone || ''}`,
      `Delivery Zip: ${data.zip || ''}`,
      `Approx Qty: ${data.quantity || ''}`,
      ``,
      `Project details:`,
      data.message ? data.message : '(none)',
      ``,
      `Thanks!`,
    ].join('\n');
  }
  function buildSubject() {
    return state.selected.length
      ? `Quote request — ${state.selected.length} ${state.selected.length === 1 ? 'plant' : 'plants'}`
      : `Quote request`;
  }
  function buildMailto(data) {
    return `mailto:${TO_EMAIL}?subject=${encodeURIComponent(buildSubject())}&body=${encodeURIComponent(buildEmailBody(data))}`;
  }

  async function sendViaFormspree(data) {
    const payload = {
      _subject: buildSubject(),
      _replyto: data.email || '',
      name: `${data.first_name || ''} ${data.last_name || ''}`.trim(),
      email: data.email || '',
      phone: data.phone || '',
      delivery_zip: data.zip || '',
      approx_quantity: data.quantity || '',
      plants_of_interest: state.selected.length
        ? state.selected.map(s => `${s.name} — ${s.size} (${s.category})`).join('\n')
        : '(none selected)',
      project_details: data.message || '',
      message: buildEmailBody(data),
    };
    const res = await fetch(FORM_ENDPOINT, {
      method: 'POST',
      headers: { 'Accept': 'application/json', 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err.error || `Request failed (${res.status})`);
    }
    return true;
  }

  // ---------- Wiring ----------
  function wireControls() {
    $('#search').addEventListener('input', (e) => {
      state.search = e.target.value;
      render();
    });
    $('#sort').addEventListener('change', (e) => {
      state.sort = e.target.value;
      render();
    });

    // Card interactions: toggle via CTA or checkbox
    $('#product-grid').addEventListener('click', (e) => {
      const toggle = e.target.closest('[data-toggle]');
      if (!toggle) return;
      const id = toggle.dataset.toggle;
      const p = state.products.find(x => x.id === id);
      if (p) toggleSelection(p);
    });
    // Prevent checkbox double-firing when clicking the label
    $('#product-grid').addEventListener('change', (e) => {
      if (e.target.matches('.card-check input')) {
        // toggle handler already ran on click; stop default change from double-handling
        e.stopPropagation();
      }
    });

    // Selection list remove buttons
    $('#selection-list').addEventListener('click', (e) => {
      const rm = e.target.closest('[data-remove]');
      if (!rm) return;
      removeFromSelection(rm.dataset.remove);
    });

    // Mobile nav
    $('.nav-toggle').addEventListener('click', () => {
      $('.nav-links').classList.toggle('open');
    });
    $$('.nav-links a').forEach(a => a.addEventListener('click', () => {
      $('.nav-links').classList.remove('open');
    }));

    // Open-quote triggers (nav, hero, contact, footer, selection bar)
    document.addEventListener('click', (e) => {
      const opener = e.target.closest('.open-quote');
      if (opener) {
        e.preventDefault();
        openModal();
        return;
      }
      const closer = e.target.closest('[data-close]');
      if (closer) {
        e.preventDefault();
        closeModal();
      }
    });

    // Escape closes modal
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && $('#quote-modal').classList.contains('open')) {
        closeModal();
      }
    });

    // Form submit -> send via Formspree (or fall back to mailto)
    $('#contact-form').addEventListener('submit', async (e) => {
      e.preventDefault();
      const form = e.target;
      const btn = form.querySelector('button[type="submit"]');
      const success = $('#form-success');
      const errorBox = $('#form-error');
      const data = Object.fromEntries(new FormData(form).entries());

      // Fallback if endpoint not configured yet
      if (!FORM_ENDPOINT) {
        window.location.href = buildMailto(data);
        success.textContent = 'Opening your email — just hit Send in your mail app.';
        success.classList.add('show');
        setTimeout(() => { success.classList.remove('show'); closeModal(); }, 2500);
        return;
      }

      btn.disabled = true;
      const originalLabel = btn.textContent;
      btn.textContent = 'Sending…';
      if (errorBox) errorBox.classList.remove('show');

      try {
        await sendViaFormspree(data);
        success.textContent = 'Sent. Loren will be in touch shortly.';
        success.classList.add('show');
        form.reset();
        state.selected = [];
        renderSelectionBar();
        renderSelectionList();
        // Re-render cards to clear checked states
        render();
        setTimeout(() => { success.classList.remove('show'); closeModal(); }, 2200);
      } catch (err) {
        console.error(err);
        if (errorBox) {
          errorBox.textContent = `Couldn't send: ${err.message}. You can email loren@sborganics.com directly.`;
          errorBox.classList.add('show');
        } else {
          alert(`Couldn't send: ${err.message}`);
        }
      } finally {
        btn.disabled = false;
        btn.textContent = originalLabel;
      }
    });

    // Year
    $('#year').textContent = new Date().getFullYear();
  }

  document.addEventListener('DOMContentLoaded', () => {
    wireControls();
    loadProducts();
  });
})();
