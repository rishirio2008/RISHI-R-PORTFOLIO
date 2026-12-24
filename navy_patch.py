import pathlib

p = pathlib.Path('index.html.html')
text = p.read_text(encoding='utf-8')

if '--navy:#0C1B48' in text:
    print('theme already applied')
    raise SystemExit(0)

OLD_VARS = ''':root{
 --bg:#020202;--fg:#e4e4e6;--mut:#9e9ea1;--dim:#5a5b5d;
 --lav:#b9bacf;--blue:#3d3eb2;--blue2:#6f70e8;--olive:#85896a;
 --line:rgba(228,228,230,.12);--line2:rgba(228,228,230,.07);
 --glass:rgba(10,10,13,.55);'''

NEW_VARS = ''':root{
 --navy:#0C1B48;--glacier:#62A7EA;--lemon:#F2EA1E;--ink:#08142f;
 --bg:#0C1B48;--fg:#EDF4FF;--mut:#a9c4e8;--dim:#7e9bc9;
 --lav:#F2EA1E;--blue:#62A7EA;--blue2:#8dc0f2;--olive:#62A7EA;
 --line:rgba(98,167,234,.24);--line2:rgba(98,167,234,.13);
 --glass:rgba(8,19,52,.55);'''

assert OLD_VARS in text, 'old vars not found'
text = text.replace(OLD_VARS, NEW_VARS)

OLD_BODY = 'body{background:var(--bg);color:var(--fg);font-family:var(--sans);line-height:1.6;-webkit-font-smoothing:antialiased}'
NEW_BODY = ('body{background:'
            'radial-gradient(1100px 700px at 12% -8%,rgba(98,167,234,.22),transparent 58%),'
            'radial-gradient(900px 620px at 96% 8%,rgba(242,234,30,.12),transparent 62%),'
            'radial-gradient(1000px 800px at 50% 110%,rgba(4,10,32,.8),transparent 65%),'
            'var(--bg);'
            'background-attachment:fixed;'
            'color:var(--fg);font-family:var(--sans);line-height:1.6;-webkit-font-smoothing:antialiased}')
assert OLD_BODY in text
text = text.replace(OLD_BODY, NEW_BODY)

text = text.replace('<meta name="theme-color" content="#020202">', '<meta name="theme-color" content="#0C1B48">')
text = text.replace("fill='%23020202'", "fill='%230C1B48'").replace("fill='%23e4e4e6'", "fill='%23F2EA1E'")

OLD_NAME = 'background:linear-gradient(180deg,#ffffff 0%,#e4e4e6 52%,rgba(228,228,230,.5) 100%)'
NEW_NAME = 'background:linear-gradient(180deg,#ffffff 0%,#DCEBFF 46%,rgba(98,167,234,.62) 100%)'
assert OLD_NAME in text
text = text.replace(OLD_NAME, NEW_NAME)

# project accents (glacier, lemon, pale blue, sky)
text = text.replace('--z:0px;--pc:#6f70e8', '--z:0px;--pc:#62A7EA')
text = text.replace('--z:-1200px;--pc:#b9bacf', '--z:-1200px;--pc:#F2EA1E')
text = text.replace('--z:-2400px;--pc:#c6cba4', '--z:-2400px;--pc:#a9c4e8')
text = text.replace('--z:-3600px;--pc:#e4e4e6', '--z:-3600px;--pc:#8dc0f2')

# JS palettes
text = text.replace("const cols=['228,228,230','185,186,207','111,112,232','198,203,164'];",
                    "const cols=['237,244,255','98,167,234','242,234,30','141,192,242'];")
text = text.replace("const cols=14,rows=19,pal=['#b9bacf','#6f70e8','#c6cba4','#e4e4e6','#3d3eb2'];",
                    "const cols=14,rows=19,pal=['#EDF4FF','#62A7EA','#F2EA1E','#8dc0f2'];")
text = text.replace("const pal=['#b9bacf','#6f70e8','#c6cba4','#e4e4e6','#85896a','#3d3eb2'];",
                    "const pal=['#62A7EA','#EDF4FF','#F2EA1E','#8dc0f2','#a9c4e8','#0C1B48'];")

pairs = [
    ('rgba(228,228,230,', 'rgba(237,244,255,'),
    ('rgba(185,186,207,', 'rgba(98,167,234,'),
    ('rgba(61,62,178,', 'rgba(98,167,234,'),
    ('rgba(109,112,232,', 'rgba(98,167,234,'),
    ('rgba(10,10,14,', 'rgba(8,19,52,'),
    ('rgba(10,10,13,', 'rgba(8,19,52,'),
    ('rgba(9,9,13,', 'rgba(8,19,52,'),
    ('rgba(2,2,2,', 'rgba(6,14,40,'),
    ('rgba(0,0,0,', 'rgba(2,8,26,'),
    ('#070709', '#08142f'),
    ('#050507', '#08142f'),
    ('#6f70e8', '#62A7EA'),
    ('#b9bacf', '#EDF4FF'),
    ('#c6cba4', '#8dc0f2'),
    ('#e4e4e6', '#EDF4FF'),
    ('#3d3eb2', '#62A7EA'),
    ('#85896a', '#8dc0f2'),
]
for a, b in pairs:
    text = text.replace(a, b)

# hero glow: glacier + lemon
old_frame = '.frame::before{content:"";position:absolute;inset:-34px -26px -30px;background:radial-gradient(ellipse at 50% 55%,rgba(98,167,234,.24),rgba(98,167,234,.2) 42%,transparent 72%);filter:blur(26px);z-index:-1;transform:translateZ(-40px)}'
new_frame = '.frame::before{content:"";position:absolute;inset:-34px -26px -30px;background:radial-gradient(ellipse at 50% 55%,rgba(98,167,234,.34),rgba(242,234,30,.16) 46%,transparent 72%);filter:blur(26px);z-index:-1;transform:translateZ(-40px)}'
assert old_frame in text
text = text.replace(old_frame, new_frame)

# orbs: glacier + lemon
old_orba = '.orb.a{width:min(460px,70vw);height:min(460px,70vw);background:radial-gradient(circle,rgba(98,167,234,.38),transparent 65%);left:50%;top:50%;transform:translate(-55%,-55%)}'
new_orba = '.orb.a{width:min(460px,70vw);height:min(460px,70vw);background:radial-gradient(circle,rgba(98,167,234,.48),transparent 65%);left:50%;top:50%;transform:translate(-55%,-55%)}'
assert old_orba in text
text = text.replace(old_orba, new_orba)

old_orbb = '.orb.b{width:min(360px,60vw);height:min(360px,60vw);background:radial-gradient(circle,rgba(98,167,234,.2),transparent 65%);left:50%;top:50%;transform:translate(-20%,-25%)}'
new_orbb = '.orb.b{width:min(360px,60vw);height:min(360px,60vw);background:radial-gradient(circle,rgba(242,234,30,.20),transparent 65%);left:50%;top:50%;transform:translate(-20%,-25%)}'
assert old_orbb in text
text = text.replace(old_orbb, new_orbb)

# career card: glacier glow over deep navy
old_career = '.career{position:relative;border:1px solid rgba(237,244,255,.11);border-radius:28px;padding:clamp(36px,6vw,70px);text-align:center;background:radial-gradient(ellipse at 50% 0%,rgba(98,167,234,.32),rgba(8,19,52,.45) 55%,rgba(8,19,52,.12));overflow:hidden}'
new_career = '.career{position:relative;border:1px solid rgba(98,167,234,.22);border-radius:28px;padding:clamp(36px,6vw,70px);text-align:center;background:radial-gradient(ellipse at 50% 0%,rgba(98,167,234,.34),rgba(8,19,52,.55) 55%,rgba(6,14,40,.25));overflow:hidden}'
assert old_career in text
text = text.replace(old_career, new_career)

text = text.replace('box-shadow:inset 0 0 0 1px rgba(98,167,234,.22)', 'box-shadow:inset 0 0 0 1px rgba(98,167,234,.38)')

p.write_text(text, encoding='utf-8')
print('navy theme applied')
print('ct-icon count:', text.count('class="ct-icon"'))
print('navy var:', '--navy:#0C1B48' in text)
