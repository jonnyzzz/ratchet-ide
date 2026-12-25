# Developing Ratchet IDE and its website

For whoever changes this repository, people and coding agents alike. [ide/README.md](../ide/README.md) says how to build the IDE.

The history up to 2026-12-23 is from [ij-rattle](https://github.com/jonnyzzz/ij-rattle), where the IDE and the website began. The domain moved here on 2026-12-24, and the copies there are gone. It has only the commits and
files that are about them, so some messages also name changes to the plugin. Numbers such as jonnyzzz/ij-rattle#6 in them are issues there.

## Website

The website of https://ratchet-ide.dev, in `website/`. `website/build.sh` puts it into `build/website`, and fails if a local link leads nowhere. Open `build/website/index.html` to see it.

- **Deploy with `git push origin main:website`**, once `main` has the commit. The branch `website` holds no built files, and the
  workflow refuses commits that aren't in `main`.
- **Don't have a workflow commit the built site to a branch instead.** A push with `GITHUB_TOKEN` doesn't start a Pages build.
- **The domain is set in Settings | Pages**, and not in a `CNAME` file, which GitHub ignores when a workflow deploys.
- **The page has a tab for each language.** `tabs.js` shows one at a time, and opens the right one for a link such as `#blood-install`. Without JavaScript, both are there, one after the other. The tab for Blood looks like
  [blood-lang.org](https://blood-lang.org): near black, one typewriter font, red stamps, and sentences that start small. It uses neither their logo nor their font.
- **Each tab repeats what the README of its plugin says**, [ij-rattle](https://github.com/jonnyzzz/ij-rattle#readme) or [ij-blood](https://github.com/jonnyzzz/ij-blood#readme), about features, limits, installing and supported IDEs. Change both together.
  The icons and the screenshots are copies from there too, and those of Blood are in `website/screenshots/blood`.
- **The picture at the top is a window of a released IDE behind the splash screen that is on `main`.** On a Mac, `docs/images/ide/make.py <Ratchet IDE.app> <ij-rattle> <ij-blood> docs/images/ide/window.png` starts a released IDE and saves its window.
  Then photograph `docs/images/ide/splash.html` in Chrome at 1280 × 800 and twice the size, as `website/screenshots/ratchet-ide.png`. Do both again when the splash screen changes.
- **The picture that messengers show for the main page is `website/preview.png`**, a photograph of `docs/images/preview.html` in Chrome at 1200 × 630. Messengers keep the old text and picture for days: give a changed picture a new name.
  For Telegram, send the address to [@WebpageBot](https://t.me/WebpageBot), which reads the page again for everybody.
- **No AI in the IDE, but features for agents:** the section `#agents` leads to [redvig](https://redvig.dev), the author's product for coding agents. The IDE doesn't come with it, so don't say that it does. (2026-12-24)
- **It loads nothing from other sites** and stores nothing in the browser. Besides the tabs and the gift cards, its only script, `analytics.js`, counts page views and new gift cards (`gift_card_created`, with the theorem and never the names) with PostHog, without cookies. PostHog's
  own script is a copy with a fixed checksum, from `website/build.sh`. The PostHog project needs "Cookieless tracking" on, or it drops these events. Before you send more, change `privacy.html`.
- **The gift cards are `gift.html`**, and a page for each theorem, such as `gift-next-year.html`. The names are behind the `#`, in the code of `gift-link.js`, which `node --test website/gift-link.test.mjs` tests. The code isn't a secret and proves nothing. `website/gifts.py` makes those from the files in
  `website/proofs/src`, one for each theorem. [Their README](../website/proofs/README.md) says how to add one, and what to do after merging it.
- **The pictures on the cards are drawn in `gift-scenes.js` and moved by `gift.css`.** After a change, draw the ones for messengers again: `website/build.sh`, then `python3 website/gifts.py --pictures`.
  A link's picture says "For you" and not the name: the messenger's server fetches it, and the name never gets to a server.
- **The names on a card must not leave the browser.** They are only behind the `#`, and `analytics.js` takes that off the addresses that it sends. Keep that.
- **"Share it" and "Instagram" share a picture of the card**, which `gift.js` draws in the browser from `website/cards`, with the names above it. The link is in the message and in the clipboard. Instagram has no address for sharing,
  so its button opens the phone's list of apps, or saves the picture on a computer. An iPhone shows an empty icon in that list for every picture from a website (seen on iOS 27.3), so the page shows the picture above it.
- **`favicon.ico` and `apple-touch-icon.png` are drawn from the plugin's icon.** Draw them again if it changes.
- **The page says that AnTT has checked each proof.** The workflow "Gift proofs" does it, so merge no theorem before it is green.
- **"Treat me to a coffee" on the gift cards** ("Buy Me a Coffee" is a company's name) comes after a card is copied or shared, and once more when people are back from the other app. A received card has it from the start, also before it is opened: next to the closed card, the page says what this is. On a phone that is above the card, and the buttons stay at the foot of the screen. It leads to the payment link of Stripe in `SUPPORT` in `gift.js`, where the customer chooses the amount. An empty `SUPPORT` hides all of it.
  It is for the author's work, and must not look like a price for the plugin.
- **The standalone IDE is called Ratchet IDE**, without "Rattle", which is Anthropic's. The plugin stays "Rattle and AnTT", and
  the page must keep saying that both are unofficial.
- **The prices are for Ratchet IDE, and never for the plugin.** JetBrains Marketplace's Developer Agreement, 4.4, forbids any fees for a
  free plugin. Keep prices, and links to them, out of the plugin, its description, its Marketplace page and the README.
- **The terms and the privacy policy are pages of the website:** `terms.html` and `privacy.html`. The IDE links to them. If a change of the terms
  needs a new yes from users, raise `TERMS_VERSION` in `RatchetSettings.kt`. If the IDE sends anything new, change the privacy policy first.

The repository settings that it needs, once:

1. **Settings | Pages | Source:** GitHub Actions.
2. **Settings | Environments | github-pages:** allow the branch `website` to deploy. GitHub allows only `main` by default.
3. **Settings | Pages | Custom domain:** `ratchet-ide.dev`. A domain can belong to one repository only. Without one, the site is a preview at
   https://jonnyzzz.github.io/ratchet-ide/, which the workflow keeps out of search engines, and `analytics.js` counts nothing there. After a change of the domain, deploy again. **Enforce HTTPS** stays off while
   Cloudflare is in front: see below. With GitHub's API, send only `cname`: together with `https_enforced`, it refuses the domain.

And in DNS:

| Name | Type | Value |
|---|---|---|
| `@` | A | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` |
| `@` | AAAA | `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153` |
| `www` | CNAME | `jonnyzzz.github.io` |
| `_github-pages-challenge-jonnyzzz` | TXT | from the account's **Settings | Pages | Add a domain**. Keep it, so that nobody else can take the domain on GitHub |

DNS is at Cloudflare. As of 2026-12-22 the domain is proxied there, so visitors get Cloudflare's certificate, and GitHub has
none and says that the domain isn't eligible for HTTPS. For GitHub's own certificate, and Enforce HTTPS, set the records to
**DNS only**. Browsers open `.dev` domains only over HTTPS, so the site is then unreachable until GitHub has the certificate.

### Subscriptions

For Ratchet IDE, as payment links of Stripe. They are on since 2026-12-22, and sell its development in advance: there is only a preview.

| Offer | Price | Payment link |
|---|---|---|
| Monthly | EUR 12.99 a month | `plink_1UpWIcKreBQXYrvDRygr3O51` |
| Yearly | EUR 126.89 a year | `plink_1UpWIdKreBQXYrvDwJCmQpaa` |
| A year as a gift | EUR 126.89 once | `plink_1UpWIrKreBQXYrvDv8dGyxmM` |
| To activate a gift | Free for 365 days | `plink_1UpRgHKreBQXYrvDjvh0346B`, a turned-off example with the old name |

**License keys:** subscribers were promised one with the first release. [The license service](../service/README.md) makes them, and isn't deployed yet.

**Each gift needs work by hand**, since nothing on the site runs code. After a payment for a gift, in Stripe:

1. Create a payment link like the example: the yearly price, a free trial of 365 days, no payment method needed for the trial,
   cancel if there is none at its end, and at most 1 payment. The API can copy all of its settings.
2. Send the link to the buyer's email address from the payment. Never publish it: whoever opens it first gets the year.

The recipient's subscription then ends after the year, unless they have added a payment method.

**Canceling:** subscribers do it in Stripe's customer portal, configuration `bpc_1UpY0CKreBQXYrvDPLInfHV6`. Its login page is linked on the website and
in the terms, and sends a link to the address of the subscription. It ends the subscription with the period that is paid for. Emails to
gewerbe@jonnyzzz.com are only for when that fails. The website explains the steps under `#cancel`: change it together with the settings of the portal.
**The portal gives no money back.** Withdrawals in the first 14 days come by email to gewerbe@jonnyzzz.com: if the buyer still has the right, cancel at once and
refund it in Stripe within 14 days.

**The 14 days, before sales start:** the right to withdraw from a digital product ends only if the buyer agrees to that before paying, and gets a confirmation by email
(§ 356 (6) BGB). The payment links don't ask for it yet. Set `consent_collection.terms_of_service=required` and `custom_text.terms_of_service_acceptance`, and only
once the license key really comes at once. Gifts too.

**Nothing is on sale until the IDE has a full release.** The website's buttons are off, with a tooltip that says so (2026-12-22). To turn them on, put back
the links to the payment links, and change section 4 of the terms.

## Ratchet IDE

`ide/` builds our own IDE from the source of the IntelliJ Platform. [Its README](../ide/README.md) says how, and
[LEGAL.md](../ide/LEGAL.md) has the decisions about other people's code. Read that before you add anything to the IDE.

- **Bundle nothing that isn't built from open source**, and nothing from Marketplace.
- **Change other people's source only with a patch in `ide/patches`**, one for each reason, with the reason at its top. If a patch doesn't fit after an
  update of the platform, make it anew from the changed source with `git diff`.
- **The Bazel plugin compiles against our own platform**, `ide/product/sdk`, and its build can't reach JetBrains' servers for IDEs and plugins. To bring back
  its modules for Java, Kotlin or Python, add those plugins from intellij-community to the IDE and the SDK, after a review of their licenses.
  Those for Go and Code With Me need proprietary plugins, so they stay out.
- **The IDE has no JetBrains Marketplace.** Its address in `RatchetApplicationInfo.xml` leads nowhere on purpose. (2026-12-22)
- **`smoke.py` uses a file in the visible IDE, twice:** without an answer to the question about usage statistics, and with a yes. Only the second
  may ask PostHog's server.
- **`smoke.py` fails if the IDE asks for a server that isn't in its list.** Name a new one in the privacy policy first.
- **What `verify.py` reports is new to the IDE.** Find out its origin and license first, and only then add it to `components.txt`.
- **A bundled plugin is read more strictly than an installed one.** Every module in its `plugin.xml` has to be there, or the IDE
  leaves the whole plugin out with only a warning in the log. So `smoke.py` compares the loaded plugins with the list.
- **The name Ratchet IDE isn't cleared by a lawyer yet**: see the open points in LEGAL.md.

- **The IDE never stops working without a subscription.** It asks once how it is used, has a trial of 30 days for use at work, and then reminds.
  The terms, and not the code, decide who needs a subscription.
- **License keys are signed with Ed25519.** The IDE has only the public key. `ide/test/test.sh` checks that it and the service agree.
- **Analytics need a yes** that nobody has selected for the user, and a random ID that is made only then. It is pseudonymous data, not anonymous.
  Only the plugin has code for them: it asks, keeps the answer in its persisted state component `Answer`, and sends. The IDE has none.
  `RATCHET_IDE_ANALYTICS=0` or `DO_NOT_TRACK=1` forbids them on a computer, whatever the settings say.
- **Values in `ratchet-ide.properties` are public.** Empty ones turn their feature off, as all are now.

- **The plugins come from their own repositories,** as released there. `ide/plugins.txt` lists them, and [the IDE's README](../ide/README.md#how-it-works) says how to add one.
  What is still open: [the issue](https://github.com/jonnyzzz/ratchet-ide/issues/2).

## Decisions

- **The IDE and its website have a repository of their own,** because the IDE is to have several plugins. Each plugin stays in its own. (2026-12-23)
- **The IDE bundles the platform's LSP client and its settings**, so that users can connect `antt lsp` themselves. The plugin
  still has no LSP code. (2026-12-22)
- **GitHub Releases is where the IDE's downloads are**, each with its sources next to it. (2026-12-22)
- **The IDE's version is the platform's build number, untouched, with our number at the end,** as Android Studio does: 263.9005.84.200. Our number goes on with each release, so a new version of any plugin can lead to a new IDE. (2026-12-23)
- **The IDE takes the newest release of each plugin from GitHub** and doesn't build them, so both are the same file. The plugins come out first, and the IDE after them. (2026-12-23)
- **Learning Rattle in the IDE** is [an epic](https://github.com/jonnyzzz/ratchet-ide/issues/4). Copy nothing from the course
  until its author allows it.
- **The website sends no gift cards.** The giver copies the link and sends it with their own app. German courts count a "tell a friend" email that a company's server sends as the
  company's own unasked advertising (BGH, September 12, 2013, I ZR 208/12). So add no form that sends one, no reward for sharing, and no advertising to the text of the share button. (2026-12-23)
- **"Treat me to a coffee" on the gift cards gives nothing in return** and isn't called a donation (*Spende*), since no tax-privileged organization gets it. A reward for it would make it a sale. (2026-12-23)
- **The website asks for funding openly**, as the author wants: a yellow coffee button in the header of the main page and the gift cards, and at the top, and a request in the section about the IDE, and the section `#support` with GitHub Sponsors and an address for companies and investors. Yellow is only for this.
  The same rules hold: nothing in return, and not called a donation. The plugins still don't ask for money. (2026-12-25)
- **The README has the same coffee button**, next to the build's status and as high as it, like the plugin's README. The author asked for it. It buys nothing, and isn't a price for the IDE. (2026-12-23)
- **The gift cards name "IntelliJ-based IDEs"** and not Android Studio: Google wants a notice next to each use of "Android", which a picture in a messenger can't have. (2026-12-23)

## Current state

As of 2026-12-24:

- **The newest preview is [263.9005.84.200](https://github.com/jonnyzzz/ratchet-ide/releases/tag/ide-v263.9005.84.200):** experimental, not signed, with Rattle and AnTT 1.143 and Blood 1.142 in it. The website and the README link to it: change these links with each release.
  Before it, [1.143](https://github.com/jonnyzzz/ratchet-ide/releases/tag/ide-v1.143) was built and released in ij-rattle, and [is still there](https://github.com/jonnyzzz/ij-rattle/releases/tag/ide-v1.143) too.
- **In 263.9005.84.200, the number of our release is missing** in `build.txt`, in `Info.plist` on macOS, and in the installer and the launcher for Windows. The IDE itself shows the whole number. Patch 0008 corrects it, and `verify.py` checks it,
  except in the installer. Both came after that release, and no whole build has run with them yet. The installer for the next one is the first that can tell two releases for the same platform apart. macOS still shows the
  platform's 2026.3.2 as the version, next to the build number, as Android Studio shows its own.
- **Try a patch with the tests of the module:** the IDE's build compiles these too. In a checkout of the platform with the patches, for example `./bazel.cmd build //plugins/terminal/...`
- **"IntelliJ-based, with no AI inside" is what we say everywhere:** on the splash screen, in the IDE, in the README, on the website and in the release notes. `verify.py` fails if code for AI agents, a known AI library, or a provider
  for AI completion gets in. The platform's empty frame for such completion stays, since other parts need it. The preview 1.143 still had unused code for agents in the terminal.
- **PostHog's setting "Discard client IP data" is on**, and has to stay on, as the privacy policy says.
- **Still open for the domain:** `www` leads to a 404, the domain isn't verified in the GitHub account, and Enforce HTTPS is off.
