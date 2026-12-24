import pathlib

p = pathlib.Path("index.html.html")
s = p.read_text(encoding="utf-8")

fonts = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,400..900;1,400..900&family=Playfair+Display:ital,wght@0,400..900;1,400..900&display=swap">\n'
)

anchor = '<script type="application/ld+json">'
assert s.count(anchor) == 1
s = s.replace(anchor, fonts + anchor)

old_serif = ' --serif:Georgia,"Times New Roman",Times,serif;'
new_serif = ' --serif:"Playfair Display",Georgia,"Times New Roman",Times,serif;'
old_sans = ' --sans:"Segoe UI",system-ui,-apple-system,Helvetica,Arial,sans-serif;'
new_sans = ' --sans:"Alegreya","Segoe UI",system-ui,-apple-system,Helvetica,Arial,sans-serif;'
assert old_serif in s and old_sans in s
s = s.replace(old_serif, new_serif).replace(old_sans, new_sans)

p.write_text(s, encoding="utf-8")
print("patched", len(s.encode("utf-8")))
