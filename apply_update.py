import re
tpl = open('update.template.html', encoding='utf-8').read()
old = open('index.html.html', encoding='utf-8').read()
m = re.search(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', old)
assert m, 'portrait not found'
assert tpl.count('__PORTRAIT__') == 1
open('index.html.html', 'w', encoding='utf-8').write(tpl.replace('__PORTRAIT__', m.group(0)))
print('written', len(tpl))
