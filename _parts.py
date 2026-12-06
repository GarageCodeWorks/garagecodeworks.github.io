HEAD = lambda title, desc, page: f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700&amp;family=Inter:wght@400;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://garagecodeworks.github.io/img/instancer-1024.png">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="./" aria-label="Instancer home"><img class="mark" src="img/instancer.svg" alt=""><img class="word" src="img/wordmark.svg" alt="Instancer"></a>
    <nav class="site-nav" aria-label="Main">
      <a href="./#features"{' aria-current="page"' if page=="home" else ''}>Features</a>
      <a href="privacy.html"{' aria-current="page"' if page=="privacy" else ''}>Privacy</a>
      <a href="support.html"{' aria-current="page"' if page=="support" else ''}>Support</a>
    </nav>
  </div>
</header>
'''
FOOT = '''<footer class="site-foot">
  <div class="wrap">
    <p>Instancer by GarageCodeWorks · <a href="mailto:garagecodeworks@outlook.com">garagecodeworks@outlook.com</a><br>Not affiliated with, or endorsed by, OpenAI, Anthropic, Google, Perplexity AI, Slack, Discord, Anysphere or Microsoft. Product names are trademarks of their owners.</p>
    <nav aria-label="Footer"><a href="privacy.html">Privacy</a><a href="support.html">Support</a></nav>
  </div>
</footer>
</body>
</html>
'''
