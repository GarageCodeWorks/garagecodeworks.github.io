from _parts import HEAD, FOOT
html = HEAD("Support — Instancer","Help with Instancer: getting started, sign-in tips and how to contact us.","support") + '''<main id="main" class="prose">
<div class="wrap">
<h1>Support</h1>
<p class="meta">Email <a href="mailto:garagecodeworks@outlook.com">garagecodeworks@outlook.com</a>. Usually answered within a few days.</p>
<p>Please include your Windows version, the Instancer version (Settings › About), the app you were using, what you expected and what happened. Never send passwords, sign-in codes or tokens.</p>

<h2>Getting started</h2>
<ol>
<li>Open Instancer. Get started lists the supported apps it finds on your PC. Click <strong>Add</strong> on one, or choose any app yourself.</li>
<li>On the app's page, click <strong>Create a profile</strong>. Give it a name (for example Work) and a colour.</li>
<li>Start the profile and sign in. It opens in its own window and remembers that account from then on.</li>
</ol>
<p>Press <strong>Win+Shift+I</strong> anywhere to open the quick switcher (in the Store version, turn shortcuts on first: Settings › Keyboard shortcuts).</p>

<h2>A profile signed in to the wrong account</h2>
<ul>
<li>Sign out of the app's website in your browser, or use a private window, before you sign in to a new profile.</li>
<li>Quit the normal copy of the app fully, including from the system tray.</li>
<li>Where the app offers it, sign in with your email and a code rather than a sign-in link. A link opened on the same PC can sign in the normal app instead of the profile.</li>
<li>Check the account name in the new profile before adding the next one.</li>
</ul>

<h2>App notes</h2>
<ul>
<li><strong>Gemini:</strong> in some countries Google finishes the sign-in on a local Google page (such as google.co.uk), which opens in your browser. Close that tab. Instancer restarts the Gemini profile by itself, already signed in.</li>
<li><strong>Perplexity (experimental):</strong> quit the normal Perplexity while you sign a profile in. Signing out inside a profile isn't remembered; delete and recreate the profile instead.</li>
<li><strong>Account limits (Pro):</strong> a ChatGPT or Claude profile shows its limits after that account's next reply. Claude limits need Claude Code: open it from the profile's menu once and sign in there.</li>
</ul>

<h2>A second window doesn't stay open</h2>
<p>Instancer can only separate apps that accept a different data folder. If an app ignores it, the new window may close straight away and the first one comes to the front. Apps outside Instancer's supported list are marked Untested for this reason.</p>

<h2>Free and Pro</h2>
<p>Free includes 2 apps with 2 profiles each. Profiles you already have always keep working.</p>
<ul>
<li><strong>Buy Pro:</strong> choose Upgrade in Settings › About, or in the dialog that appears at the Free limit. The Microsoft Store handles the payment.</li>
<li><strong>Pro on another PC:</strong> sign in to the Microsoft Store with the same Microsoft account and open Instancer. Pro turns on by itself.</li>
<li><strong>Refunds and payment questions</strong> go through Microsoft: see your order history at account.microsoft.com.</li>
<li><strong>Have a licence key?</strong> Enter it in Settings › About › Enter licence key.</li>
</ul>

<h2>Removing Instancer</h2>
<p>Uninstall it from Windows Settings › Apps. Your profile folders stay in <code>%USERPROFILE%\\.instancer</code> so you don't lose sign-ins by accident. Delete that folder if you want them gone.</p>

<h2>Privacy</h2>
<p>Instancer collects no data. See the <a href="privacy.html">privacy policy</a>.</p>
</div>
</main>
''' + FOOT
open("support.html","w").write(html)
