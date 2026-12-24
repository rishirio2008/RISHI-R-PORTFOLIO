import pathlib

OLD_CSS = '''/* contact */
.big-mail{display:inline-block;font-family:var(--serif);font-style:italic;font-size:clamp(1.7rem,5.6vw,4.3rem);line-height:1;letter-spacing:-.02em;border-bottom:1px solid rgba(228,228,230,.2);padding-bottom:12px;margin:6px 0 34px;transition:.3s;word-break:break-all}
.big-mail:hover{color:var(--lav);border-color:var(--lav)}
.contact-note{color:var(--mut);max-width:560px;margin:-24px 0 30px}
.ct{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:13px}
.ct .card{padding:20px 22px;transition:.3s;border-radius:16px}
.ct .card:hover{transform:translateY(-4px);border-color:rgba(185,186,207,.45);box-shadow:0 22px 54px rgba(0,0,0,.45)}
.ct small{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.2em;text-transform:uppercase;color:var(--dim);margin-bottom:8px}
.ct a,.ct span.val{font-size:.92rem;color:var(--fg);transition:.25s}
.ct a:hover{color:var(--lav)}'''

NEW_CSS = '''/* contact */
.contact-note{color:var(--mut);max-width:560px;margin:-24px 0 34px}
.ct-icons{display:flex;flex-wrap:wrap;gap:14px;margin:0 0 4px}
.ct-icon{position:relative;width:60px;height:60px;border-radius:50%;display:grid;place-items:center;color:var(--fg);background:rgba(10,10,14,.45);border:1px solid rgba(228,228,230,.14);backdrop-filter:blur(14px);transition:transform .3s,background .3s,border-color .3s,color .3s,box-shadow .3s}
.ct-icon svg{width:24px;height:24px;display:block}
.ct-icon:hover,.ct-icon:focus-visible{transform:translateY(-4px);color:#070709;background:var(--lav);border-color:var(--lav);box-shadow:0 16px 40px rgba(61,62,178,.45);outline:none}
.ct-icon::after{content:attr(data-label);position:absolute;bottom:calc(100% + 10px);left:50%;transform:translate(-50%,6px);font-family:var(--mono);font-size:9px;letter-spacing:.16em;text-transform:uppercase;color:var(--fg);background:rgba(10,10,14,.92);border:1px solid rgba(228,228,230,.16);padding:7px 12px;border-radius:99px;white-space:nowrap;opacity:0;pointer-events:none;transition:.25s}
.ct-icon:hover::after,.ct-icon:focus-visible::after{opacity:1;transform:translate(-50%,0)}
.ct-loc{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--dim);margin:20px 0 0}'''

OLD_HTML = ''' <a class="big-mail rv" href="mailto:rishirio2008@gmail.com">rishirio2008@gmail.com</a>
 <div class="ct rv">
  <div class="glass card"><small>LinkedIn</small><a href="https://www.linkedin.com/in/rishi-r-62b48b455" target="_blank" rel="noopener">linkedin.com/in/rishi-r ↗</a></div>
  <div class="glass card"><small>GitHub</small><a href="https://github.com/rishirio2008" target="_blank" rel="noopener">github.com/rishirio2008 ↗</a></div>
  <div class="glass card"><small>Instagram</small><a href="https://www.instagram.com/hey.rioxx_/" target="_blank" rel="noopener">instagram.com/hey.rioxx_ ↗</a></div>
  <div class="glass card"><small>Phone</small><a href="tel:+919363910805">+91 93639 10805</a></div>
  <div class="glass card"><small>Location</small><span class="val">Chennai, Tamil Nadu, India</span></div>
 </div>'''

NEW_HTML = ''' <div class="ct-icons rv">
  <a class="ct-icon" href="mailto:rishirio2008@gmail.com" aria-label="Email: rishirio2008@gmail.com" data-label="Email" title="rishirio2008@gmail.com"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="4.5" width="19" height="15" rx="3"/><path d="M3.5 7.5l8.5 6 8.5-6"/></svg></a>
  <a class="ct-icon" href="https://www.linkedin.com/in/rishi-r-62b48b455" target="_blank" rel="noopener" aria-label="LinkedIn: rishi-r" data-label="LinkedIn" title="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3V9zm6.5 0h3.8v1.7h.05c.53-.95 1.83-1.95 3.77-1.95 4.03 0 4.78 2.6 4.78 5.98V21h-4v-5.5c0-1.31-.02-3-1.83-3-1.83 0-2.11 1.43-2.11 2.9V21h-4V9z"/></svg></a>
  <a class="ct-icon" href="https://github.com/rishirio2008" target="_blank" rel="noopener" aria-label="GitHub: rishirio2008" data-label="GitHub" title="GitHub"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5a12 12 0 0 0-3.79 23.39c.6.11.82-.26.82-.58v-2.03c-3.34.73-4.04-1.61-4.04-1.61-.55-1.39-1.34-1.76-1.34-1.76-1.09-.75.08-.73.08-.73 1.21.08 1.84 1.24 1.84 1.24 1.07 1.84 2.81 1.31 3.5 1 .11-.78.42-1.31.76-1.61-2.67-.3-5.47-1.33-5.47-5.93 0-1.31.47-2.38 1.24-3.22-.12-.3-.54-1.52.12-3.18 0 0 1.01-.32 3.3 1.23a11.5 11.5 0 0 1 6 0c2.29-1.55 3.3-1.23 3.3-1.23.66 1.66.24 2.88.12 3.18.77.84 1.24 1.91 1.24 3.22 0 4.61-2.81 5.62-5.49 5.92.43.37.82 1.1.82 2.22v3.29c0 .32.21.7.83.58A12 12 0 0 0 12 .5z"/></svg></a>
  <a class="ct-icon" href="https://www.instagram.com/hey.rioxx_/" target="_blank" rel="noopener" aria-label="Instagram: hey.rioxx_" data-label="Instagram" title="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg></a>
  <a class="ct-icon" href="tel:+919363910805" aria-label="Phone: +91 93639 10805" data-label="Phone" title="+91 93639 10805"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg></a>
 </div>
 <p class="ct-loc rv">Chennai, Tamil Nadu, India</p>'''

p = pathlib.Path('index.html.html')
text = p.read_text(encoding='utf-8')
if 'ct-icons' in text:
    print('already updated')
else:
    assert OLD_CSS in text, 'old CSS not found'
    assert OLD_HTML in text, 'old HTML not found'
    text = text.replace(OLD_CSS, NEW_CSS).replace(OLD_HTML, NEW_HTML)
    p.write_text(text, encoding='utf-8')
    print('contact links changed to icons')
    print('ct-icon count:', text.count('ct-icon'))
