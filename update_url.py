import pathlib

OLD = "https://rishi-r-portfolio.vercel.app"
NEW = "https://rishi-r-portfolio-iota.vercel.app"

for name in ["index.html.html", "robots.txt", "sitemap.xml"]:
    p = pathlib.Path(name)
    text = p.read_text(encoding="utf-8")
    print(name, "replacements:", text.count(OLD))
    p.write_text(text.replace(OLD, NEW), encoding="utf-8")
