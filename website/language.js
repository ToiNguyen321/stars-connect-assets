const languageNames = {
  en: ['English', 'Language'],
  'zh-Hans': ['简体中文', '语言'],
  ja: ['日本語', '言語'],
  es: ['Español', 'Idioma'],
  'pt-BR': ['Português (Brasil)', 'Idioma']
};
const picker = document.querySelector('#language');
const preferenceKey = 'stars-connect-language';
let copy;

function matchLanguage(tag) {
  const base = tag?.toLowerCase().split('-')[0];
  return Object.keys(languageNames).find(code => code.split('-')[0] === base);
}

function initialLanguage() {
  const requested = new URLSearchParams(location.search).get('lang');
  if (matchLanguage(requested)) return matchLanguage(requested);
  if (location.hash === '#english') return 'en';
  try {
    const saved = localStorage.getItem(preferenceKey);
    if (Object.hasOwn(languageNames, saved)) return saved;
  } catch {} // Storage may be disabled.
  return (navigator.languages || [navigator.language]).map(matchLanguage).find(Boolean) || 'en';
}

function applyLanguage(code) {
  document.documentElement.lang = picker.value = code;
  picker.setAttribute('aria-label', languageNames[code][1]);
  const articles = document.querySelectorAll('article[lang]');
  if (articles.length) {
    for (const article of articles) article.hidden = article.lang !== code;
    document.title = 'Stars Connect · ' + document.querySelector('article:not([hidden]) h1').textContent;
  } else {
    copy = messages[code];
    document.title = copy.title;
    document.querySelector('meta[name="description"]').content = copy.description;
    document.querySelectorAll('[data-i18n]').forEach(el => {
      el.textContent = copy[el.dataset.i18n].replace('{device}', el.dataset.platform);
    });
    document.querySelectorAll('[data-label]').forEach(el => {
      el.setAttribute(el.matches('img') ? 'alt' : 'aria-label', copy[el.dataset.label]);
    });
  }
  document.querySelectorAll('a[href^="privacy.html"],a[href^="delete-data.html"]').forEach(link => {
    link.search = '?lang=' + code;
  });
  document.dispatchEvent(new Event('localechange'));
}

for (const [code, [name]] of Object.entries(languageNames)) {
  const option = new Option(name, code);
  option.lang = code;
  picker.add(option);
}
applyLanguage(initialLanguage());
picker.hidden = false;
picker.onchange = () => {
  const code = picker.value;
  try { localStorage.setItem(preferenceKey, code); } catch {}
  const url = new URL(location.href);
  url.searchParams.set('lang', code);
  if (['#english', '#vi'].includes(url.hash)) url.hash = '';
  applyLanguage(code);
  try { history.replaceState(null, '', url); } catch {}
};
