import re

OLD_HEAD = '''<title>Rishi R — EEE Student & Machine Learning Enthusiast</title>
<meta name="description" content="Portfolio of Rishi R, B.Tech EEE student at Saveetha Engineering College, Chennai. Projects in machine learning, energy and sustainability.">'''

NEW_HEAD = '''<title>Rishi R | EEE Student & Machine Learning Enthusiast — Portfolio</title>
<meta name="description" content="Official portfolio of Rishi R — B.Tech Electrical and Electronics Engineering (EEE) student at Saveetha Engineering College, Chennai. Projects in machine learning, smart energy, electric vehicles and sustainability.">
<meta name="author" content="Rishi R">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="https://rishi-r-portfolio.vercel.app/">
<meta name="theme-color" content="#020202">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Rishi R — Portfolio">
<meta property="og:title" content="Rishi R — EEE Student & Machine Learning Enthusiast">
<meta property="og:description" content="Portfolio of Rishi R, B.Tech EEE student at Saveetha Engineering College, Chennai. Projects in machine learning, energy and sustainability.">
<meta property="og:url" content="https://rishi-r-portfolio.vercel.app/">
<meta property="profile:first_name" content="Rishi">
<meta property="profile:last_name" content="R">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="Rishi R — EEE Student & Machine Learning Enthusiast">
<meta name="twitter:description" content="Portfolio of Rishi R, B.Tech EEE student at Saveetha Engineering College, Chennai.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23020202'/%3E%3Ctext x='32' y='46' font-family='Georgia,serif' font-style='italic' font-size='42' text-anchor='middle' fill='%23e4e4e6'%3ER%3C/text%3E%3C/svg%3E">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","@id":"https://rishi-r-portfolio.vercel.app/#person","name":"Rishi R","givenName":"Rishi","familyName":"R","url":"https://rishi-r-portfolio.vercel.app/","jobTitle":"B.Tech Electrical and Electronics Engineering Student","description":"B.Tech EEE student at Saveetha Engineering College, Chennai, with projects in machine learning, smart energy and sustainability.","email":"mailto:rishirio2008@gmail.com","telephone":"+91-93639-10805","address":{"@type":"PostalAddress","addressLocality":"Chennai","addressRegion":"Tamil Nadu","addressCountry":"IN"},"alumniOf":{"@type":"CollegeOrUniversity","name":"Saveetha Engineering College"},"knowsAbout":["Electrical Engineering","Machine Learning","Python","Renewable Energy","Electric Vehicles","Smart Energy Management","Sustainability"],"sameAs":["https://www.linkedin.com/in/rishi-r-62b48b455","https://github.com/rishirio2008","https://www.instagram.com/hey.rioxx_/"]}
</script>'''

ROBOTS = '''User-agent: *
Allow: /

Sitemap: https://rishi-r-portfolio.vercel.app/sitemap.xml
'''

SITEMAP = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://rishi-r-portfolio.vercel.app/</loc>
    <lastmod>2026-12-20</lastmod>
    <changefreq>monthly</changefreq>
    <priority>1.0</priority>
  </url>
</urlset>
'''

page = open('index.html.html', encoding='utf-8').read()
assert page.count(OLD_HEAD) == 1, 'old head not found exactly once'
page = page.replace(OLD_HEAD, NEW_HEAD)
open('index.html.html', 'w', encoding='utf-8').write(page)
open('robots.txt', 'w', encoding='utf-8').write(ROBOTS)
open('sitemap.xml', 'w', encoding='utf-8').write(SITEMAP)
print('seo updated', len(page))
