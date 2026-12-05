from _parts import HEAD, FOOT
def ic(p): return f'<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
def win(top,label,init,colour):
    return f'''<div class="win" style="top:{top}%"><div class="bar"><span class="dot" style="background:{colour}"></span>{label} · App</div><div class="body"><span class="ln" style="width:70%"></span><span class="ln" style="width:48%"></span><span class="who" style="color:{colour}">Signed in as {label.lower()}@…</span></div></div>'''
PIC = f'''<div class="picture" aria-hidden="true">
  <div class="source"><span class="tile">A</span><span>Your app</span></div>
  <svg class="lines" viewBox="0 0 160 300" preserveAspectRatio="none" fill="none" stroke="#3a4150" stroke-width="2" stroke-linecap="round" stroke-dasharray="4 6"><path d="M0 150 C 70 150, 70 46, 160 46"/><path d="M0 150 L160 150"/><path d="M0 150 C 70 150, 70 254, 160 254"/></svg>
  {win(1.3,"Work","W","#A3E635")}{win(34.7,"Personal","P","#60A5FA")}{win(68,"Client","C","#FB923C")}
</div>'''
FEATURES = [
 ('<rect x="3" y="4" width="14" height="12" rx="2"/><path d="M3 8h14"/>',"A separate sign-in for each profile","Each profile has its own folder for sign-in, chats and settings, so work and personal accounts never mix."),
 ('<path d="M10 3v14M3 10h14"/>',"Uses the apps you already have","Instancer doesn't change or patch your apps. It starts the copy you installed, pointed at a different folder."),
 ('<circle cx="9" cy="9" r="5"/><path d="M13 13l4 4"/>',"Switch in a keystroke","Win+Shift+I opens a quick switcher from anywhere. Type a profile, press Enter."),
 ('<path d="M4 15V9l6-5 6 5v6a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z"/>',"Lives in the tray","See what's running, start a profile or stop everything from the tray, without opening a window."),
 ('<rect x="4" y="8" width="12" height="9" rx="2"/><path d="M7 8V6a3 3 0 0 1 6 0v2"/>',"Stays on your PC","No account, no tracking, no data collection. Your profiles and sign-ins never leave your PC."),
 ('<path d="M4 6h12M4 10h8M4 14h10"/>',"Command line and links","Start, stop or show a profile from a script, a shortcut or an instancer:// link (Pro)."),
 ('<path d="M4 10a6 6 0 1 0 12 0a6 6 0 1 0-12 0"/><path d="M10 6v4l3 2"/>',"Bring in your current sign-in","Turn the account you're already using into a profile, so you don't have to sign in again."),
 ('<rect x="2" y="4" width="7" height="12" rx="1.5"/><rect x="11" y="4" width="7" height="12" rx="1.5"/>',"Side by side in one click","Arrange puts every open window of an app next to each other, and Groups start a whole set of profiles together (Pro)."),
 ('<path d="M3 15l4-5 3 3 4-6 3 4"/>',"See each account's limits","ChatGPT and Claude 5-hour and weekly use per account, with reset times, read from files the apps keep on your PC (Pro)."),
]
CARDS = "".join(f'<div class="card"><span class="ico">{ic(p)}</span><h3>{t}</h3><p>{d}</p></div>' for p,t,d in FEATURES)
html = HEAD("Instancer — two or more accounts of ChatGPT, Claude, Gemini and more on Windows","Run separate signed-in profiles of ChatGPT, Claude, Gemini, Perplexity, Slack and other desktop apps you already have on Windows, side by side.","home") + f'''<main id="main">
<section class="hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">For Windows 10 and 11</p>
      <h1>Run your apps as more than one person</h1>
      <p class="lead">A work and a personal ChatGPT. A Gemini for your Google account and one for school. A Claude for each client. Instancer opens the desktop apps you already have in separate profiles, each signed in to a different account, side by side.</p>
      <p class="apps">Verified with <strong>ChatGPT</strong>, <strong>Claude</strong>, <strong>Gemini</strong>, <strong>Perplexity</strong>, <strong>Slack</strong> and <strong>Discord</strong>.</p>
      <div class="actions">
        <a class="btn btn-primary" href="https://apps.microsoft.com/detail/9NPL6X5KMVPC?mode=direct">Get it from the Microsoft Store</a>
        <a class="btn btn-ghost" href="#see-it">See it</a>
      </div>
      <p class="note">Free for 2 apps with 2 profiles each. Pro is a one-off purchase.</p>
    </div>
    {PIC}
  </div>
</section>
<section class="band" id="see-it">
  <div class="wrap">
    <div class="section-head"><h2>Two accounts, open together</h2><p>Each profile runs in its own window and stays signed in as a different person.</p></div>
    <figure class="shot"><video src="img/instancer-demo.mp4" poster="img/instancer-demo-poster.jpg" width="1920" height="1080" autoplay muted loop playsinline controls preload="metadata" aria-label="Demo: two ChatGPT profiles started from Instancer, each signed in to a different account, shown side by side."></video></figure>
  </div>
</section>
<section class="band" id="features">
  <div class="wrap">
    <div class="section-head"><h2>Work and personal, without signing out</h2><p>Keep a work account and a personal one open at the same time, or split one account by client or project.</p></div>
    <div class="grid">{CARDS}</div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="section-head"><h2>How it works</h2></div>
    <ol class="steps">
      <li><h3>Add an app</h3><p>Instancer finds supported apps on your PC. Pick one, or choose any app yourself.</p></li>
      <li><h3>Make profiles</h3><p>One for each account, or several for the same one. Give each a name and a colour.</p></li>
      <li><h3>Start and sign in</h3><p>Each profile opens in its own window and remembers its own account from then on.</p></li>
    </ol>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="section-head"><h2>Free and Pro</h2></div>
    <div class="plans">
      <div class="card"><h3>Free</h3><ul><li>2 apps, 2 profiles each</li><li>Bring in the account you're already signed into</li><li>Tray, quick switcher, Start menu and desktop shortcuts</li><li>Window labels, profile colours and a Verified badge on tested apps</li><li>Memory used by each profile</li></ul></div>
      <div class="card"><h3>Pro · £7.99 once</h3><ul><li>Unlimited apps and profiles</li><li>Arrange windows side by side, and Groups that start together</li><li>ChatGPT and Claude limits per account, with reset times</li><li>Open Claude Code, Codex or Gemini CLI signed in as a profile's account</li><li>Your own shortcut for each profile, command line, instancer:// links and the local API</li><li>One-off purchase in the app, through the Microsoft Store. No subscription.</li></ul></div>
    </div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="section-head"><h2>Questions</h2></div>
    <dl class="faq">
      <dt>Does Instancer change my apps?</dt><dd>No. It starts the copy you installed, with its own data folder for each profile. Your normal copy of the app keeps working as before.</dd>
      <dt>Is my data uploaded anywhere?</dt><dd>No. Profiles, sign-ins and settings stay on your PC. See the <a href="privacy.html">privacy policy</a>.</dd>
      <dt>How do I get Pro?</dt><dd>Choose Upgrade in Instancer (Settings › About, or when you reach the Free limit). The Microsoft Store handles the payment, and Pro follows your Microsoft account to your other PCs.</dd>
      <dt>What do I need?</dt><dd>Windows 10 (version 2004 or later) or Windows 11, 64-bit, and the apps you want to use already installed.</dd>
      <dt>Which apps work?</dt><dd>ChatGPT, Claude, Gemini, Perplexity, Slack and Discord are tested with two accounts side by side and carry a Verified badge in the app. Perplexity is marked experimental. Cursor and other Electron apps can be added too and are marked Untested.</dd>
      <dt>Can I see how much of my AI plan I've used?</dt><dd>With Pro, each ChatGPT and Claude profile shows its 5-hour and weekly use and when it resets. The figures come from files the apps write on your PC and update after that account's next reply. Instancer never calls OpenAI or Anthropic and never uses your sign-in. Gemini and Perplexity don't publish usage, so they aren't shown.</dd>
    </dl>
  </div>
</section>
<section class="band cta">
  <div class="wrap">
    <h2>Try it free</h2>
    <p>Get Instancer from the Microsoft Store. It's free for 2 apps with 2 profiles each, and Pro is a one-off £7.99.</p>
    <a class="btn btn-primary" href="https://apps.microsoft.com/detail/9NPL6X5KMVPC?mode=direct">Get it from the Microsoft Store</a>
  </div>
</section>
</main>
''' + FOOT
open("index.html","w").write(html)
