// Opening logic. All times are South African (UTC+2, no daylight saving).
const OPENING = Date.UTC(2027, 1, 1); // 1 Feb 2027, as an SA calendar date
const DAY = 864e5;

function isHoliday(ms) {
  const d = new Date(ms), y = d.getUTCFullYear();
  const list = [[1, 1], [3, 21], [4, 27], [5, 1], [6, 16], [8, 9], [9, 24], [12, 16], [12, 25], [12, 26]]
    .map(([m, n]) => Date.UTC(y, m - 1, n));
  // A holiday on a Sunday moves the day off to Monday.
  list.filter(t => new Date(t).getUTCDay() === 0).forEach(t => list.push(t + DAY));
  // Easter Sunday (anonymous Gregorian algorithm): Good Friday and Family Day.
  const a = y % 19, b = y / 100 | 0, c = y % 100, h = (19 * a + b - (b / 4 | 0) - ((b - ((b + 8) / 25 | 0) + 1) / 3 | 0) + 15) % 30;
  const l = (32 + 2 * (b % 4) + 2 * (c / 4 | 0) - h - c % 4) % 7, m = (a + 11 * h + 22 * l) / 451 | 0, n = h + l - 7 * m + 114;
  const easter = Date.UTC(y, (n / 31 | 0) - 1, n % 31 + 1);
  list.push(easter - 2 * DAY, easter + DAY);
  return list.includes(Date.UTC(y, d.getUTCMonth(), d.getUTCDate()));
}

function status(now) {
  const sa = now + 2 * 36e5, today = Math.floor(sa / DAY) * DAY, mins = (sa - today) / 6e4;
  const daysToGo = (OPENING - today) / DAY;
  if (daysToGo > 0) return { open: false, daysToGo, row: null, text: 'Opening 1 February 2027' };
  const dow = new Date(today).getUTCDay(), holiday = isHoliday(today);
  const close = holiday || dow === 0 ? 780 : dow === 6 ? 900 : 1050;
  const open = mins >= 540 && mins < close;
  const t = { 780: '13:00', 900: '15:00', 1050: '17:30' }[close];
  return { open, daysToGo: 0, row: holiday ? 'h' : String(dow),
    text: open ? `Open now until ${t}` : mins < 540 ? 'Opens today at 9:00' : 'Opens tomorrow at 9:00' };
}

if (typeof module !== 'undefined') module.exports = { status, isHoliday };
else {
  const s = status(Date.now());
  if (s.daysToGo === 0) {
    document.querySelectorAll('[data-preopen]').forEach(e => e.remove());
    document.querySelectorAll('[data-open-only]').forEach(e => { e.hidden = false; });
  }
  document.querySelectorAll('[data-status]').forEach(e => { e.textContent = s.text; e.classList.toggle('is-open', s.open); });
  document.querySelectorAll('[data-days]').forEach(e => { e.textContent = s.daysToGo === 1 ? '1 day to go' : `${s.daysToGo} days to go`; });
  if (s.row) document.querySelector(`[data-day~="${s.row}"]`)?.classList.add('today');

  // Close the phone menu when a link in it jumps within this page.
  const menu = document.querySelector('#menu');
  menu?.addEventListener('click', e => { if (e.target.closest('a')) menu.hidePopover?.(); });

  const form = document.querySelector('#contact-form');
  form?.addEventListener('submit', async e => {
    e.preventDefault();
    const btn = form.querySelector('button'), out = form.querySelector('[role=status]');
    btn.disabled = true; out.className = ''; out.textContent = 'Sending your message…';
    try {
      const r = await fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), {
        method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(form) });
      const j = await r.json();
      // FormSubmit answers 200 with success:"false" when it did not deliver.
      if (!r.ok || String(j.success) !== 'true') throw new Error(j.message);
      form.reset(); out.className = 'ok'; out.textContent = 'Message sent. We will get back to you.';
    } catch (err) {
      console.error(err);
      out.className = 'bad'; out.textContent = `Your message was not sent. Try again, or call ${form.dataset.phone}.`;
    }
    btn.disabled = false;
  });
}
