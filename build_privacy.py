from _parts import HEAD, FOOT
html = HEAD("Privacy policy — Instancer","What Instancer does and doesn't do with your data.","privacy") + '''<main id="main" class="prose">
<div class="wrap">
<h1>Privacy policy</h1>
<p class="meta">Instancer by GarageCodeWorks · Last updated 5 December 2026</p>

<div class="callout"><p><strong>In short:</strong> Instancer has no account, collects nothing, and sends nothing to us. The Microsoft Store version only talks to the Microsoft Store, to check and buy Pro. Your profiles, sign-ins and settings stay on your PC.</p></div>

<h2>Who we are</h2>
<p>Instancer is made by GarageCodeWorks (Adam Corbally, United Kingdom). Contact: <a href="mailto:garagecodeworks@outlook.com">garagecodeworks@outlook.com</a>.</p>

<h2>What we collect</h2>
<p>Nothing. Instancer has no telemetry, analytics, advertising or crash reporting, and no account of its own. We don't receive your name, email, usage, files or sign-ins.</p>

<h2>Network</h2>
<p>The Microsoft Store version of Instancer doesn't contact us or any other server. It asks Windows' Microsoft Store service whether your account owns Instancer Pro, and opens the Store's own purchase window when you choose Upgrade. It doesn't check for updates (the Store does that) and doesn't download its own pages; its guides are built in.</p>
<p>The apps you open with Instancer are separate programs. When you sign in to one, it talks to its own service under its own privacy policy. Instancer doesn't sit in the middle of that traffic or read it.</p>

<h2>What stays on your PC</h2>
<ul>
<li><strong>Profiles.</strong> Each profile is a folder under <code>%USERPROFILE%\\.instancer\\instances</code> (on a PC that used Instancer before version 1.0, <code>.electrons</code>). If your user folder path contains a space, profiles go under <code>C:\\Users\\Public\\instancer\\&lt;id&gt;\\instances</code>, where <code>&lt;id&gt;</code> is a fingerprint of your Windows account name, not the name itself. The apps you start write their own sign-in data into these folders.</li>
<li><strong>Your list of apps and profiles</strong> (<code>library.json</code>) and a local log (<code>electrons.log</code>) in the same folder. The log records launch details such as program paths. It doesn't record account names, passwords, tokens or cookie contents.</li>
<li><strong>Settings</strong> such as theme, language and shortcuts, in <code>%LOCALAPPDATA%\\Instancer\\config.json</code>. A Store install may keep this inside its own package folder; it's still on your PC.</li>
<li><strong>A licence key</strong>, if you enter one, in the same settings file. It's checked on your PC, never online. A key may contain a short one-way fingerprint of the email it was issued to.</li>
</ul>
<p>Deleting a profile in Instancer deletes its folder. Uninstalling Instancer leaves your profile folders in place, so you don't lose sign-ins by accident; delete the <code>.instancer</code> folder yourself if you want them gone.</p>

<h2>What Instancer looks at on your PC</h2>
<ul>
<li><strong>Installed apps.</strong> To find apps you can add, it reads the list of installed programs and Store apps. That list isn't sent anywhere.</li>
<li><strong>Running programs.</strong> To show which profiles are running, it reads the names and command lines of running programs on your PC to find the ones it started. It only stops programs it started.</li>
<li><strong>Link handling.</strong> For a few supported apps, while a profile is running, Instancer temporarily points that app's sign-in links at the profile so the sign-in lands in the right window, and puts the original setting back afterwards.</li>
<li><strong>Memory use</strong> of the programs it started, and of itself, to show on each profile.</li>
<li><strong>Bringing in your current sign-in.</strong> If you choose it, Instancer moves the app's own data folder into a new profile and keeps a backup. Nothing is copied anywhere else.</li>
<li><strong>Account limits (Pro).</strong> For ChatGPT, Instancer reads the usage figures the app writes into each profile's own folder after a reply. For Claude, it reads a small file written by a status-line script it adds to that profile's own Claude Code settings, when you open Claude Code from Instancer. It reads only the limit percentages and reset times, never your chats, and makes no network calls to OpenAI or Anthropic.</li>
<li><strong>Command-line tools (Pro).</strong> Opening Claude Code, Codex or Gemini CLI from a profile starts that tool on your PC with its settings folder inside the profile. The tool then talks to its own service under its own privacy policy.</li>
<li><strong>Perplexity.</strong> Perplexity keeps its sign-in in Windows Credential Manager, shared by every copy. While a Perplexity profile is in use, Instancer swaps Perplexity's own Credential Manager entries for that profile's, and keeps each profile's copy in its folder, encrypted by Windows for your account only. It touches no other entries.</li>
<li><strong>Gemini.</strong> While a Gemini profile runs, Instancer reads Gemini's own log on your PC to notice when a sign-in finishes in your browser, so it can restart that profile signed in.</li>
<li><strong>Optional Windows features</strong> in Settings: window titles and icons that show the profile, Start menu entries for profiles, starting with Windows, keyboard shortcuts and <code>instancer://</code> links. In the Store version these start off until you turn them on. The command line only answers commands typed on your own PC, from your own Windows account.</li>
</ul>

<h2>The Microsoft Store</h2>
<p>When you get Instancer from the Microsoft Store, Microsoft handles the download, updates and any purchase under the <a href="https://privacy.microsoft.com/privacystatement">Microsoft Privacy Statement</a>. We may see the summary reports the Store gives every developer, such as numbers of installs and crash counts, which don't identify you.</p>

<h2>If you email us</h2>
<p>If you contact us, we use your email and message only to reply, and delete them when they're no longer needed. Please don't send passwords, sign-in codes or tokens.</p>

<h2>Children</h2>
<p>Instancer is a general-purpose tool and collects no data from anyone, including children.</p>

<h2>Changes</h2>
<p>If this policy changes, we'll update this page and the date at the top.</p>
</div>
</main>
''' + FOOT
open("privacy.html","w").write(html)
