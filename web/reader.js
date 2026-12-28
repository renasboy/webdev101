const root = document.documentElement;
const menu = document.querySelector('details');
const narrow = matchMedia('(max-width:800px)');
function syncMenu() {
  menu.open = !narrow.matches;
}
syncMenu();
narrow.addEventListener('change', syncMenu);
const chapters = Array.from(document.querySelectorAll('nav a'));
const headings = chapters.map(a => document.getElementById(a.hash.slice(1)));
function markChapter() {
  const active = headings.filter(h => h.getBoundingClientRect().top <= 125).pop();
  chapters.forEach((a,i) => a.classList.toggle('active', headings[i] === active));
}
addEventListener('scroll', markChapter, { passive: true });
markChapter();
chapters.forEach(a => a.onclick = () => { if (narrow.matches) menu.open = false; });
document.querySelector('input').oninput = e => {
  const query = e.target.value.trim().toLowerCase();
  chapters.forEach((a,i) => {
    let el = headings[i], found = false;
    do {
      found ||= el.textContent.toLowerCase().includes(query);
      el = el.nextElementSibling;
    } while (el && el.tagName !== 'H2');
    a.hidden = !found;
  });
};
const theme = document.querySelector('#theme');
function showTheme(dark) {
  root.classList.toggle('dark', dark);
  theme.title = dark ? 'Switch to light mode' : 'Switch to dark mode';
  theme.setAttribute('aria-label', theme.title);
}
let savedTheme;
try { savedTheme = localStorage.getItem('palette'); } catch {}
showTheme(savedTheme === 'dark');
theme.onclick = () => {
  const dark = !root.classList.contains('dark');
  showTheme(dark);
  try { localStorage.setItem('palette', dark ? 'dark' : 'light'); } catch {}
};
for (const code of document.querySelectorAll('pre code')) {
  const btn = document.createElement('button');
  btn.className = 'copy';
  btn.textContent = 'Copy';
  btn.onclick = async () => {
    try {
      await navigator.clipboard.writeText(code.textContent);
      btn.textContent = 'Copied';
    } catch {
      const selection = getSelection();
      selection.selectAllChildren(code);
      btn.textContent = 'Selected · copy manually';
    }
    setTimeout(() => btn.textContent = 'Copy', 2000);
  };
  code.before(btn);
}
