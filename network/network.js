/* DeryCode Sales Network — client */
(function () {
  var API = window.NETWORK_API;
  var state = { token: null, adminToken: null, rules: [], courses: [], me: null };

  var $ = function (sel) { return document.querySelector(sel); };
  var $$ = function (sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); };
  var ugx = function (n) { return 'UGX ' + Number(n || 0).toLocaleString('en-UG'); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]; }); };
  var pillClass = function (status) {
    var s = String(status || '').toLowerCase();
    if (['verified', 'trained', 'active', 'productive', 'paid', 'approved', 'payable'].indexOf(s) >= 0) return 'green';
    if (['validating', 'pending', 'registered', 'invited'].indexOf(s) >= 0) return 'amber';
    if (['suspended', 'reversed', 'disputed', 'not selected'].indexOf(s) >= 0) return 'red';
    return 'grey';
  };

  function call(payload) {
    return fetch(API, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    }).then(function (r) { return r.json().then(function (d) { d.__status = r.status; return d; }); });
  }

  function say(el, message, ok) {
    if (!el) return;
    el.textContent = message;
    el.className = 'result ' + (ok ? 'ok' : 'bad');
  }

  /* ---------- nav ---------- */
  var burger = $('#burger');
  if (burger) burger.addEventListener('click', function () {
    var nav = $('#topnav');
    nav.classList.toggle('open');
    burger.setAttribute('aria-expanded', nav.classList.contains('open') ? 'true' : 'false');
  });

  /* ---------- public content ---------- */
  var RANKS = [
    ['Sales Agent', 'Entry rank. Sells every published product once trained and verified.'],
    ['Senior Sales Agent', 'Consistent seller with a track record of collected revenue.'],
    ['Team Leader', 'Five verified direct agents, UGX 500,000 personal collected sales, training complete, approved by management.'],
    ['Senior Team Leader', 'Leads leaders. Higher override on team sales, approved by management.'],
    ['Regional Manager', 'Owns a region: agent growth, sales and service delivery across districts.'],
    ['National Sales Manager', 'Owns the national network, targets and leadership development.']
  ];
  $('#ranks-grid').innerHTML = RANKS.map(function (r) {
    return '<div class="rank"><b>' + esc(r[0]) + '</b><span>' + esc(r[1]) + '</span></div>';
  }).join('');

  function renderRates() {
    var body = $('#rates-table tbody');
    if (!state.rules.length) {
      body.innerHTML = '<tr><td colspan="3">Commission rates are being published. Check back shortly.</td></tr>';
      return;
    }
    body.innerHTML = state.rules.map(function (r) {
      return '<tr><td><b>' + esc(r.product_name) + '</b><div class="muted" style="font-size:.82rem">' + esc(r.product_code) + '</div></td>' +
        '<td><b>' + esc(r.direct_rate_pct) + '%</b></td><td>' + ugx(r.min_collected) + '</td></tr>';
    }).join('');
    $('#fact-products').textContent = state.rules.length;
    var sel = $('#sale-product');
    if (sel) sel.innerHTML = state.rules.map(function (r) {
      return '<option value="' + esc(r.product_code) + '">' + esc(r.product_name) + '</option>';
    }).join('');
  }

  function renderCourses() {
    var grid = $('#training-grid');
    if (!state.courses.length) { grid.innerHTML = '<p class="muted">Courses load with the network.</p>'; return; }
    grid.innerHTML = state.courses.map(function (c) {
      return '<div class="card"><h3>' + esc(c.title) + '</h3><p class="muted">' + esc(c.summary || ('For ' + (c.audience === 'all' ? 'every agent' : 'team leaders') + '.')) + '</p>' +
        (c.required_for_rank ? '<span class="pill amber">Required for ' + esc(c.required_for_rank.replace(/_/g, ' ')) + '</span>' : '<span class="pill grey">Core</span>') + '</div>';
    }).join('');
  }

  call({ action: 'rules' }).then(function (d) { state.rules = (d && d.rules) || []; renderRates(); }).catch(function () { renderRates(); });
  call({ action: 'courses' }).then(function (d) { state.courses = (d && d.courses) || []; renderCourses(); }).catch(function () { renderCourses(); });

  /* referral code from the link */
  var params = new URLSearchParams(location.search);
  var refFromLink = params.get('ref');
  if (refFromLink) {
    var refInput = $('#ref-input');
    if (refInput) refInput.value = refFromLink.toUpperCase();
    var joinBox = $('#join');
    if (joinBox && !location.hash) location.hash = '#join';
  }

  /* ---------- join ---------- */
  $('#join-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var f = e.target;
    var out = $('#join-result');
    say(out, 'Creating your account…', true);
    call({
      action: 'join',
      full_name: f.full_name.value,
      phone: f.phone.value,
      email: f.email.value,
      district: f.district.value,
      region: f.region.value,
      ref: f.ref.value,
      pin: f.pin.value,
      consent: f.consent.checked
    }).then(function (d) {
      if (!d.ok) { say(out, d.error || 'Could not create the account.', false); return; }
      out.className = 'result ok';
      out.innerHTML = 'Account created. Your agent code is <code>' + esc(d.agent.agent_code) + '</code> and your referral code is <code>' +
        esc(d.agent.referral_code) + '</code>. ' + esc(d.message) + ' Sign in below to see your dashboard.';
      f.reset();
      var loginPhone = $('#login-form').phone;
      if (loginPhone) loginPhone.value = d.agent.agent_code ? '' : '';
    }).catch(function () { say(out, 'Network error. Try again.', false); });
  });

  /* ---------- login ---------- */
  $('#login-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var f = e.target;
    var out = $('#login-result');
    say(out, 'Signing in…', true);
    call({ action: 'login', phone: f.phone.value, pin: f.pin.value }).then(function (d) {
      if (!d.ok) { say(out, d.error || 'Could not sign in.', false); return; }
      state.token = d.token;
      sessionStorage.setItem('dcn_token', d.token);
      say(out, 'Signed in. Your dashboard is below.', true);
      loadMe(true);
    }).catch(function () { say(out, 'Network error. Try again.', false); });
  });

  $('#signout').addEventListener('click', function () {
    state.token = null;
    sessionStorage.removeItem('dcn_token');
    $('#dashboard').classList.add('hidden');
    $('#signin').classList.remove('hidden');
    setNav(false);
    $('#signin').scrollIntoView({ behavior: 'smooth' });
  });

  $('#copy-ref').addEventListener('click', function () {
    var input = $('#ref-link');
    input.select();
    try { document.execCommand('copy'); } catch (err) {}
    if (navigator.clipboard) navigator.clipboard.writeText(input.value).catch(function () {});
    var btn = $('#copy-ref');
    btn.textContent = 'Copied';
    setTimeout(function () { btn.textContent = 'Copy'; }, 1600);
  });

  /* ---------- dashboard ---------- */
  function loadMe(scroll) {
    if (!state.token) return;
    call({ action: 'me', token: state.token }).then(function (d) {
      if (!d.ok) {
        sessionStorage.removeItem('dcn_token');
        state.token = null;
        var out = $('#login-result');
        if (out) say(out, d.error || 'Session expired. Sign in again.', false);
        $('#signin').classList.remove('hidden');
        setNav(false);
        return;
      }
      state.me = d;
      renderMe(d);
      setNav(true);
      if (scroll) {
        var dash = $('#dashboard');
        dash.scrollIntoView({ behavior: 'smooth', block: 'start' });
        var first = dash.querySelector('input,button');
        if (first && first.focus) setTimeout(function () { first.focus({ preventScroll: true }); }, 400);
      }
    }).catch(function () {
      var out = $('#login-result');
      if (out) say(out, 'Network error. Try again.', false);
    });
  }

  /* the header link follows the session: Sign in, or My dashboard */
  function setNav(signedIn) {
    var a = $('#nav-signin');
    if (!a) return;
    a.textContent = signedIn ? 'My dashboard' : 'Sign in';
    a.setAttribute('href', signedIn ? '#dashboard' : '#signin');
  }

  function renderMe(d) {
    $('#dashboard').classList.remove('hidden');
    $('#dash-name').textContent = d.agent.full_name;
    $('#dash-meta').innerHTML = esc(d.agent.agent_code) + ' · ' + esc(d.agent.rank_label) + ' · ' +
      '<span class="pill ' + pillClass(d.agent.status) + '">' + esc(d.agent.status) + '</span>' +
      (d.agent.parent_code ? ' · joined through ' + esc(d.agent.parent_code) : ' · top level agent');

    var s = d.stats;
    $('#dash-stats').innerHTML = [
      ['Direct agents', s.directs], ['Verified directs', s.directs_verified], ['Sales', s.sales_count],
      ['Collected', ugx(s.personal_collected)], ['Commission earned', ugx(s.commission_earned)],
      ['Commission paid', ugx(s.commission_paid)], ['Training', s.training_completed]
    ].map(function (x) { return '<div class="stat"><b>' + esc(x[1]) + '</b><span>' + esc(x[0]) + '</span></div>'; }).join('');

    $('#ref-link').value = d.referral_link;

    var p = d.promotion;
    var pct = function (have, need) { return Math.min(100, Math.round((have / need) * 100)); };
    $('#promo').innerHTML =
      '<div class="muted" style="font-size:.86rem">Verified direct agents: ' + p.have.recruits + ' of ' + p.need.recruits + '</div>' +
      '<div class="bar-line"><i style="width:' + pct(p.have.recruits, p.need.recruits) + '%"></i></div>' +
      '<div class="muted" style="font-size:.86rem">Personal collected sales: ' + ugx(p.have.collected) + ' of ' + ugx(p.need.collected) + '</div>' +
      '<div class="bar-line"><i style="width:' + pct(p.have.collected, p.need.collected) + '%"></i></div>' +
      '<div class="muted" style="font-size:.86rem">Training: ' + (p.have.training ? 'complete' : 'not started') + '</div>' +
      '<div class="bar-line"><i style="width:' + (p.have.training ? 100 : 0) + '%"></i></div>' +
      (p.met ? '<span class="pill green">Eligible to apply for Team Leader</span>' : '<span class="pill grey">Team Leader criteria not yet met</span>');

    $('#team-list').innerHTML = d.team.length ? d.team.map(function (t) {
      return '<div class="item"><div class="top"><span>' + esc(t.full_name) + '</span><span class="pill ' + pillClass(t.status) + '">' + esc(t.status) + '</span></div>' +
        '<div class="sub">' + esc(t.agent_code) + ' · ' + esc(t.rank_label) + (t.district ? ' · ' + esc(t.district) : '') + '</div></div>';
    }).join('') : '<p class="muted">No direct agents yet. Share your referral link.</p>';

    $('#sales-list').innerHTML = d.sales.length ? d.sales.map(function (x) {
      return '<div class="item"><div class="top"><span>' + esc(x.product_name || x.product_code) + '</span><span class="pill ' + pillClass(x.status) + '">' + esc(x.status) + '</span></div>' +
        '<div class="sub">' + esc(x.reference) + ' · ' + ugx(x.collected_amount) + ' collected</div></div>';
    }).join('') : '<p class="muted">No sales recorded yet.</p>';

    $('#comm-list').innerHTML = d.commissions.length ? d.commissions.map(function (c) {
      return '<div class="item"><div class="top"><span>' + ugx(c.amount) + '</span><span class="pill ' + pillClass(c.status) + '">' + esc(c.status) + '</span></div>' +
        '<div class="sub">' + esc(c.type) + ' · ' + esc(c.rate_pct) + '% of ' + ugx(c.base_amount) + ' · ' + esc(c.sale_reference || '') + '</div></div>';
    }).join('') : '<p class="muted">No commission yet. Commission appears when a sale is approved and revenue collected.</p>';

    var done = {};
    (d.training || []).forEach(function (t) { done[t.course_code] = true; });
    $('#training-list').innerHTML = state.courses.length ? state.courses.map(function (c) {
      var isDone = done[c.course_code];
      return '<div class="item"><div class="top"><span>' + esc(c.title) + '</span>' +
        (isDone ? '<span class="pill green">Completed</span>' : '<button class="btn outline small" data-course="' + esc(c.course_code) + '">Mark complete</button>') + '</div>' +
        '<div class="sub">' + esc(c.audience === 'all' ? 'All agents' : 'Team leaders') + '</div></div>';
    }).join('') : '<p class="muted">Courses are loading.</p>';
  }

  document.addEventListener('click', function (e) {
    var btn = e.target.closest ? e.target.closest('[data-course]') : null;
    if (!btn || !state.token) return;
    btn.disabled = true;
    call({ action: 'training.complete', token: state.token, course_code: btn.getAttribute('data-course') }).then(function (d) {
      btn.disabled = false;
      loadMe();
    });
  });

  /* ---------- admin ---------- */
  $('#admin-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var out = $('#admin-result');
    say(out, 'Checking…', true);
    call({ action: 'admin.login', password: e.target.password.value }).then(function (d) {
      if (!d.ok) { say(out, d.error || 'Wrong password.', false); return; }
      state.adminToken = d.token;
      sessionStorage.setItem('dcn_admin', d.token);
      say(out, 'Console open.', true);
      $('#admin-panel').classList.remove('hidden');
      loadAdmin();
    });
  });

  function loadAdmin() {
    if (!state.adminToken) return;
    call({ action: 'admin.overview', token: state.adminToken }).then(function (d) {
      if (!d.ok) return;
      var t = d.totals;
      $('#admin-stats').innerHTML = [
        ['Agents', t.agents], ['Registered', t.by_status.registered || 0], ['Verified', t.by_status.verified || 0],
        ['Sales', t.sales], ['Collected', ugx(t.collected)], ['Payable', ugx(t.payable)], ['Paid', ugx(t.paid)]
      ].map(function (x) { return '<div class="stat"><b>' + esc(x[1]) + '</b><span>' + esc(x[0]) + '</span></div>'; }).join('');

      $('#admin-commissions').innerHTML = d.commissions.length ? d.commissions.map(function (c) {
        var actions = '';
        if (c.status === 'Validating') actions = '<button class="btn outline small" data-comm="' + esc(c.id) + '" data-decision="approve">Approve</button>';
        else if (c.status === 'Approved') actions = '<button class="btn primary small" data-comm="' + esc(c.id) + '" data-decision="payable">Make payable</button>';
        else if (c.status === 'Payable') actions = '<button class="btn primary small" data-comm="' + esc(c.id) + '" data-decision="pay">Mark paid</button>';
        return '<div class="item"><div class="top"><span>' + esc(c.agent_code) + ' · ' + ugx(c.amount) + '</span><span class="pill ' + pillClass(c.status) + '">' + esc(c.status) + '</span></div>' +
          '<div class="sub">' + esc(c.type) + ' ' + esc(c.rate_pct) + '% · ' + esc(c.sale_reference) + '</div>' +
          (actions ? '<div style="margin-top:8px">' + actions + '</div>' : '') + '</div>';
      }).join('') : '<p class="muted">No commission entries yet.</p>';

      $('#admin-agents').innerHTML = d.recent_agents.length ? d.recent_agents.map(function (a) {
        return '<div class="item"><div class="top"><span>' + esc(a.full_name) + '</span><span class="pill ' + pillClass(a.status) + '">' + esc(a.status) + '</span></div>' +
          '<div class="sub">' + esc(a.agent_code) + ' · ' + esc(a.rank_label) + ' · ' + esc(a.district || a.region || '') + (a.parent_code ? ' · upline ' + esc(a.parent_code) : '') + '</div></div>';
      }).join('') : '<p class="muted">No agents yet.</p>';
    });
  }

  document.addEventListener('click', function (e) {
    var btn = e.target.closest ? e.target.closest('[data-comm]') : null;
    if (!btn || !state.adminToken) return;
    btn.disabled = true;
    call({ action: 'admin.commission.decide', token: state.adminToken, commission_id: btn.getAttribute('data-comm'), decision: btn.getAttribute('data-decision') })
      .then(function () { loadAdmin(); });
  });

  $('#sale-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var f = e.target, out = $('#sale-result');
    say(out, 'Recording…', true);
    call({
      action: 'admin.sale.record', token: state.adminToken,
      agent_code: f.agent_code.value, product_code: f.product_code.value,
      customer_name: f.customer_name.value, customer_phone: f.customer_phone.value,
      gross_amount: f.gross_amount.value, collected_amount: f.collected_amount.value,
      reference: f.reference.value
    }).then(function (d) {
      if (!d.ok) { say(out, d.error || 'Could not record the sale.', false); return; }
      say(out, 'Sale ' + d.sale.reference + ' recorded as ' + d.sale.status + '.', true);
      f.reference.value = d.sale.reference;
      loadAdmin();
    });
  });

  $('#approve-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var f = e.target, out = $('#approve-result');
    var op = (e.submitter && e.submitter.value) || 'approve';
    say(out, 'Working…', true);
    call({ action: op === 'reverse' ? 'admin.sale.reverse' : 'admin.sale.approve', token: state.adminToken, reference: f.reference.value })
      .then(function (d) {
        if (d.error) { say(out, d.error, false); return; }
        if (d.blocked && d.blocked.length) { say(out, d.blocked.join(' '), false); return; }
        if (op === 'reverse') say(out, 'Reversed. Commission entries reversed: ' + d.reversed + ', disputed: ' + d.disputed + '.', true);
        else say(out, 'Approved. Commission entries created: ' + d.created + '.', true);
        loadAdmin();
      });
  });

  $('#verify-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var f = e.target, out = $('#verify-result');
    var op = (e.submitter && e.submitter.value) || 'verify';
    call({ action: 'admin.' + op, token: state.adminToken, agent_code: f.agent_code.value }).then(function (d) {
      if (!d.ok) { say(out, d.error || 'Failed.', false); return; }
      say(out, 'Agent ' + d.agent.agent_code + ' is now ' + d.agent.status + '.', true);
      loadAdmin();
    });
  });

  /* resume session */
  var saved = sessionStorage.getItem('dcn_token');
  if (saved) { state.token = saved; loadMe(false); }
  var savedAdmin = sessionStorage.getItem('dcn_admin');
  if (savedAdmin) {
    state.adminToken = savedAdmin;
    $('#admin-panel').classList.remove('hidden');
    loadAdmin();
  }
})();
