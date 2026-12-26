/* DeryCode Careers — page behaviour and application submission */
(function () {
  var API = window.CAREERS_API || "";
  var POSITIONS = window.CAREERS_POSITIONS || [];

  /* ---------- mobile menu ---------- */
  var burger = document.getElementById("burger");
  var nav = document.getElementById("nav");
  if (burger && nav) {
    burger.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") {
        nav.classList.remove("open");
        burger.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* ---------- live status from the API ---------- */
  fetch(API, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ action: "jobs" }),
  })
    .then(function (r) { return r.json(); })
    .then(function (d) {
      if (!d || !d.ok) return;
      var published = {};
      (d.jobs || []).forEach(function (j) { published[j.slug] = j; });
      document.querySelectorAll("[data-status]").forEach(function (el) {
        var job = published[el.getAttribute("data-status")];
        if (job) {
          el.textContent = "Open";
          el.className = "tag green";
        }
      });
    })
    .catch(function () { /* offline: keep the expression-of-interest label */ });

  /* ---------- filters ---------- */
  var q = document.getElementById("q");
  var fdept = document.getElementById("fdept");
  var ftype = document.getElementById("ftype");
  var count = document.getElementById("count");
  var none = document.getElementById("none");

  function apply() {
    var term = (q && q.value || "").trim().toLowerCase();
    var dept = fdept && fdept.value;
    var type = ftype && ftype.value;
    var shown = 0;
    document.querySelectorAll("[data-job]").forEach(function (card) {
      var okTerm = !term || card.getAttribute("data-title").indexOf(term) > -1;
      var okDept = !dept || card.getAttribute("data-dept") === dept;
      var okType = !type || card.getAttribute("data-type") === type;
      var show = okTerm && okDept && okType;
      card.style.display = show ? "" : "none";
      if (show) shown++;
    });
    document.querySelectorAll("[data-deptblock]").forEach(function (block) {
      var any = Array.prototype.some.call(
        block.querySelectorAll("[data-job]"),
        function (c) { return c.style.display !== "none"; }
      );
      block.style.display = any ? "" : "none";
    });
    if (count) count.textContent = shown + " position" + (shown === 1 ? "" : "s") + " shown";
    if (none) none.style.display = shown ? "none" : "block";
  }
  [q, fdept, ftype].forEach(function (el) {
    if (el) {
      el.addEventListener("input", apply);
      el.addEventListener("change", apply);
    }
  });

  /* ---------- deep link ?role=slug ---------- */
  var params = new URLSearchParams(location.search);
  var wanted = params.get("role");
  var sel = document.getElementById("position_slug");
  if (wanted && sel) {
    for (var i = 0; i < sel.options.length; i++) {
      if (sel.options[i].value === wanted) {
        sel.selectedIndex = i;
        var match = POSITIONS.filter(function (p) { return p.slug === wanted; })[0];
        var pref = document.getElementById("employment_preference");
        if (match && pref) {
          for (var k = 0; k < pref.options.length; k++) {
            if (pref.options[k].value === match.employment_type) pref.selectedIndex = k;
          }
        }
        break;
      }
    }
  }

  /* ---------- CV picker ---------- */
  var fileInput = document.getElementById("cv");
  var drop = document.getElementById("drop");
  var cvName = document.getElementById("cvname");
  var chosen = null;
  var MAX = 5 * 1024 * 1024;
  var OK_MIME = ["application/pdf", "application/msword",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document"];

  function take(file) {
    if (!file) return;
    if (OK_MIME.indexOf(file.type) === -1) {
      showResult(false, "That file type is not accepted. Use PDF, DOC or DOCX.");
      return;
    }
    if (file.size > MAX) {
      showResult(false, "That file is " + (file.size / 1048576).toFixed(1) + " MB. The limit is 5 MB.");
      return;
    }
    chosen = file;
    if (cvName) cvName.textContent = file.name + " · " + (file.size / 1024).toFixed(0) + " KB";
  }
  if (drop && fileInput) {
    drop.addEventListener("click", function () { fileInput.click(); });
    fileInput.addEventListener("change", function () { take(fileInput.files[0]); });
    ["dragenter", "dragover"].forEach(function (ev) {
      drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add("hot"); });
    });
    ["dragleave", "drop"].forEach(function (ev) {
      drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove("hot"); });
    });
    drop.addEventListener("drop", function (e) {
      if (e.dataTransfer && e.dataTransfer.files[0]) take(e.dataTransfer.files[0]);
    });
  }

  function showResult(ok, message, ref) {
    var box = document.getElementById("result");
    if (!box) return;
    box.className = "result " + (ok ? "ok" : "bad");
    box.innerHTML = ok
      ? "<strong>Application received.</strong>" +
        (ref ? '<span class="ref">' + ref + "</span>" : "") +
        "<span>" + message + "</span>"
      : "<strong>Not sent.</strong><span>" + message + "</span>";
    box.scrollIntoView({ behavior: "smooth", block: "center" });
  }

  /* ---------- submit ---------- */
  var form = document.getElementById("appform");
  var send = document.getElementById("send");
  if (!form) return;

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var val = function (id) { var el = document.getElementById(id); return el ? el.value.trim() : ""; };
    var consent = document.getElementById("consent");
    var problems = [];
    if (val("full_name").length < 3) problems.push("your full name");
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val("email"))) problems.push("a valid email");
    if (val("phone").replace(/\D/g, "").length < 9) problems.push("a valid telephone number");
    if (!val("district")) problems.push("your district");
    if (val("experience_summary").length < 10) problems.push("your relevant experience");
    if (val("introduction").length < 40) problems.push("a short introduction of at least 40 characters");
    if (val("why_join").length < 10) problems.push("why you want to join");
    if (!consent || !consent.checked) problems.push("consent to process your application");
    if (problems.length) {
      showResult(false, "Please complete: " + problems.join(", ") + ".");
      return;
    }
    if (!chosen) {
      showResult(false, "Attach your CV as a PDF, DOC or DOCX file.");
      return;
    }

    var match = POSITIONS.filter(function (p) { return p.slug === val("position_slug"); })[0] || {};
    send.disabled = true;
    send.textContent = "Sending…";

    var reader = new FileReader();
    reader.onload = function () {
      var payload = {
        action: "apply",
        position_slug: val("position_slug"),
        position_title: match.title || val("position_slug"),
        department: match.department || "",
        full_name: val("full_name"),
        email: val("email"),
        phone: val("phone"),
        district: val("district"),
        region: val("region"),
        education_level: val("education_level"),
        professional_qualifications: val("professional_qualifications"),
        experience_summary: val("experience_summary"),
        employment_preference: val("employment_preference"),
        introduction: val("introduction"),
        why_join: val("why_join"),
        portfolio_url: val("portfolio_url"),
        consent: true,
        source: "careers-page",
        cv_file_name: chosen.name,
        cv_mime: chosen.type,
        cv_base64: String(reader.result).split(",")[1],
      };
      fetch(API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      })
        .then(function (r) { return r.json().then(function (d) { return { s: r.status, d: d }; }); })
        .then(function (res) {
          if (res.s === 201 && res.d.ok) {
            showResult(true, res.d.message + " We have your CV and your details.", res.d.reference);
            form.reset();
            chosen = null;
            if (cvName) cvName.textContent = "No file selected";
          } else {
            showResult(false, res.d.error || "The server rejected the application.");
          }
        })
        .catch(function () {
          showResult(false, "We could not reach the server. Check your connection and try again, or send your CV on WhatsApp.");
        })
        .finally(function () {
          send.disabled = false;
          send.textContent = "Submit application";
        });
    };
    reader.onerror = function () {
      send.disabled = false;
      send.textContent = "Submit application";
      showResult(false, "The CV could not be read. Try choosing the file again.");
    };
    reader.readAsDataURL(chosen);
  });
})();
