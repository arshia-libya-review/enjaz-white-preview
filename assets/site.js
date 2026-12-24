(function () {
  // remember the country choice
  document.querySelectorAll('.switch a').forEach(function (a) {
    a.addEventListener('click', function () {
      var m = (a.getAttribute('href') || '').match(/(ly|eg)\/?$/);
      if (m) { try { localStorage.setItem('enjaz_region', m[1]); } catch (e) {} }
    });
  });

  var f = document.getElementById('trial-form');
  if (!f) return;
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var get = function (id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; };
    var name = get('name'), phone = get('phone'), biz = get('business'), note = get('note');
    var bad = false;
    ['name', 'phone'].forEach(function (id) {
      var el = document.getElementById(id);
      if (!el) return;
      if (!el.value.trim()) { el.style.borderColor = '#B91C1C'; bad = true; }
      else { el.style.borderColor = ''; }
    });
    if (bad) return;
    var lines = [
      'مرحبًا إنجاز، عايز أجرّب البوت مجانًا.',
      'الاسم: ' + name,
      'واتساب: ' + phone
    ];
    if (biz) lines.push('نوع الشغل: ' + biz);
    if (note) lines.push('ملاحظات: ' + note);
    var url = 'https://wa.me/' + (window.ENJAZ_WA || '') + '?text=' + encodeURIComponent(lines.join('\n'));
    window.open(url, '_blank', 'noopener');
  });
})();
