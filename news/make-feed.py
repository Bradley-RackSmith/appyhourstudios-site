"""Rebuild news/feed.xml (Atom) from the posts in news/index.html.
Run from the repo root after adding a post:  python3 news/make-feed.py"""
import re, html

s = open('news/index.html').read()
posts = re.findall(r'<article class="post" id="([^"]+)">(.*?)</article>', s, re.S)
entries = []
for pid, body in posts:
    date = re.search(r'datetime="([^"]+)"', body).group(1)
    title = html.unescape(re.sub('<[^>]+>', '', re.search(r'<h2>(.*?)</h2>', body).group(1)))
    content = re.sub(r'<div class="post-head">.*?</div></div>', '', body, flags=re.S)
    content = content.replace('href="/', 'href="https://appyhourstudios.com/').strip()
    content = re.sub(r'<p class="post-links">(.*?)</p>', lambda m: '<p>' + m.group(1).replace('</a><a', '</a> · <a') + '</p>', content)
    summary = html.unescape(re.sub('<[^>]+>', '', re.search(r'<p>(.*?)</p>', body, re.S).group(1)))
    entries.append(f'''  <entry>
    <title>{html.escape(title)}</title>
    <link href="https://appyhourstudios.com/news/#{pid}"/>
    <id>https://appyhourstudios.com/news/#{pid}</id>
    <updated>{date}T12:00:00-05:00</updated>
    <summary>{html.escape(summary)}</summary>
    <content type="html">{html.escape(content)}</content>
  </entry>''')
newest = re.search(r'datetime="([^"]+)"', posts[0][1]).group(1)
nl = '\n'
open('news/feed.xml', 'w').write(f'''<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>Appy Hour Studios news</title>
  <subtitle>New iPhone games and apps from Appy Hour Studios, and the updates that bring new things to them.</subtitle>
  <link href="https://appyhourstudios.com/news/feed.xml" rel="self"/>
  <link href="https://appyhourstudios.com/news/"/>
  <id>https://appyhourstudios.com/news/</id>
  <updated>{newest}T12:00:00-05:00</updated>
  <author><name>Appy Hour Studios</name></author>
  <icon>https://appyhourstudios.com/assets/icon-192.png</icon>
{nl.join(entries)}
</feed>
''')
print(len(entries), 'posts written to news/feed.xml')
