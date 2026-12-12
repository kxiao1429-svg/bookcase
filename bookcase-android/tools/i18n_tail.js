  var LANGS = [
    { id: 'zh-CN', label: '简体中文' },
    { id: 'zh-TW', label: '繁體中文' },
    { id: 'en', label: 'English' },
    { id: 'ru', label: 'Русский' }
  ];
  var KEY = 'bookcase-lang';
  var SKIP = /^(SCRIPT|STYLE|NOSCRIPT|TEXTAREA|CODE|PRE)$/i;
  var ATTRS = ['placeholder', 'title', 'aria-label', 'alt'];

  function detect() {
    var nav = String(navigator.language || navigator.userLanguage || 'zh-CN').toLowerCase();
    if (nav.indexOf('zh') === 0) {
      return (nav.indexOf('tw') >= 0 || nav.indexOf('hk') >= 0 || nav.indexOf('hant') >= 0) ? 'zh-TW' : 'zh-CN';
    }
    if (nav.indexOf('ru') === 0) return 'ru';
    return 'en';
  }

  var lang;
  try {
    var saved = localStorage.getItem(KEY);
    if (saved && EXACT[saved]) lang = saved;
  } catch (e) { /* 隐私模式 */ }
  if (!lang) lang = detect();

  function tr(raw) {
    if (!raw) return raw;
    var dict = EXACT[lang];
    if (!dict) return raw;
    var body = String(raw).replace(/\s+/g, ' ').trim();
    if (!body) return raw;
    var lead = raw.slice(0, raw.indexOf(body));
    var tail = raw.slice(raw.indexOf(body) + body.length);
    if (dict[body] !== undefined) {
      return lead + dict[body] + tail;
    }
    var rules = RULES[lang];
    for (var i = 0; rules && i < rules.length; i++) {
      var re = new RegExp(rules[i][0]);
      if (re.test(body)) return lead + body.replace(re, rules[i][1]) + tail;
    }
    return raw;
  }

  function walk(node) {
    if (node.nodeType === 3) {
      if (node.__bcSrc === undefined) node.__bcSrc = node.nodeValue;
      var out = tr(node.__bcSrc);
      if (out !== node.nodeValue) node.nodeValue = out;
      return;
    }
    if (node.nodeType !== 1) return;
    if (SKIP.test(node.tagName)) return;
    for (var a = 0; a < ATTRS.length; a++) {
      var name = ATTRS[a];
      if (node.hasAttribute && node.hasAttribute(name)) {
        if (node.__bcAttr === undefined) node.__bcAttr = {};
        if (node.__bcAttr[name] === undefined) node.__bcAttr[name] = node.getAttribute(name);
        var val = tr(node.__bcAttr[name]);
        if (val !== node.getAttribute(name)) node.setAttribute(name, val);
      }
    }
    for (var c = node.firstChild; c; c = c.nextSibling) walk(c);
  }

  function apply(root) {
    try { walk(root || document.body); } catch (e) { /* 忽略 */ }
  }

  var pending = false;
  function schedule() {
    if (pending) return;
    pending = true;
    var run = function () { pending = false; apply(document.body); };
    if (window.requestAnimationFrame) requestAnimationFrame(run);
    else setTimeout(run, 16);
  }

  function startObserver() {
    if (!window.MutationObserver || !document.body) return;
    var mo = new MutationObserver(function (list) {
      for (var i = 0; i < list.length; i++) {
        var m = list[i];
        if (m.type === 'attributes' || (m.type === 'childList' && m.addedNodes && m.addedNodes.length)) {
          schedule();
          return;
        }
      }
    });
    mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ATTRS });
  }

  function setLang(next) {
    if (!EXACT[next]) next = 'zh-CN';
    lang = next;
    try { localStorage.setItem(KEY, next); } catch (e) { /* 忽略 */ }
    document.documentElement.setAttribute('lang', next);
    var sel = document.querySelector('#langSel');
    if (sel && sel.value !== next) sel.value = next;
    apply(document.body);
    document.title = tr('书库');
    try { document.dispatchEvent(new CustomEvent('bc:lang', { detail: next })); } catch (e) { /* 忽略 */ }
  }

  function guide(i) {
    var list = GUIDE[lang] || GUIDE['zh-CN'];
    return list[i] || GUIDE['zh-CN'][i] || { t: '', b: '', n: '' };
  }

  function boot() {
    document.documentElement.setAttribute('lang', lang);
    apply(document.body);
    document.title = tr('书库');
    startObserver();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

  return { t: tr, apply: apply, setLang: setLang, getLang: function () { return lang; }, langs: LANGS, guide: guide };
