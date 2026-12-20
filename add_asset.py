import re, base64

page = open('index.html.html', encoding='utf-8').read()
m = re.search(r'data:image/jpeg;base64,([A-Za-z0-9+/=]+)', page)
assert m, 'portrait not found'
open('portrait.jpg', 'wb').write(base64.b64decode(m.group(1)))

og_old = '<meta property="og:url" content="https://rishi-r-portfolio.vercel.app/">'
og_new = og_old + '\n<meta property="og:image" content="https://raw.githubusercontent.com/rishirio2008/RISHI-R-PORTFOLIO/main/portrait.jpg">\n<meta property="og:image:width" content="586">\n<meta property="og:image:height" content="800">\n<meta property="og:image:alt" content="Portrait of Rishi R">'
assert page.count(og_old) == 1, 'og:url not found once'
page = page.replace(og_old, og_new)

tc_old = '<meta name="twitter:card" content="summary">'
assert page.count(tc_old) == 1, 'twitter card not found once'
page = page.replace(tc_old, '<meta name="twitter:card" content="summary_large_image">')

tw_old = '<meta name="twitter:description" content="Portfolio of Rishi R, B.Tech EEE student at Saveetha Engineering College, Chennai.">'
tw_new = tw_old + '\n<meta name="twitter:image" content="https://raw.githubusercontent.com/rishirio2008/RISHI-R-PORTFOLIO/main/portrait.jpg">'
assert page.count(tw_old) == 1, 'twitter description not found once'
page = page.replace(tw_old, tw_new)

open('index.html.html', 'w', encoding='utf-8').write(page)
print('asset added', len(page))
