# 📰 BeaRSS

**English** · [Français](README.fr.md)

A light, private, installable RSS/Atom reader for phones, tablets and large desktop screens, with a catalogue of 850+ sources from around the world. No account, no ads, no tracking.

![Version](https://img.shields.io/badge/version-0.1.0-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![PWA](https://img.shields.io/badge/PWA-installable-purple)

**Try it:** https://maxibernz.github.io/bearss/

![BeaRSS preview](docs/screenshot.png)

> **Status:** 0.1.0, early version. Expect rough edges and please report them.

## 📚 Contents

[What is RSS?](#-what-is-rss) · [Features](#-features) · [Quick start](#-quick-start) · [Install](#-install) · [Shortcuts](#-gestures-and-shortcuts) · [Backup](#-backup) · [Privacy](#-privacy) · [Troubleshooting](#-troubleshooting) · [Project files](#-project-files) · [License](#-license)

## 📡 What is RSS?

Many websites publish a *feed*: a list of their latest articles. An RSS reader gathers the feeds you choose in one place, in date order, with no recommendation algorithm.

## ✨ Features

**Finding sources**
- Catalogue of press, magazines, blogs and organisations, filtered by country, continent, topic and language
- Add any website: BeaRSS looks for its feed
- Sources without a known feed keep a link to their website

**Organising**
- Subscriptions by topic, by continent and country, or in your own folders
- Labels: saved keyword searches that gather matching articles from all your feeds
- Favourites, unread and today filters, search, bulk actions

**Reading**
- Full article view inside the app, when the site allows it
- Choose what you load: headlines only, text, or text with photos, audio and video
- 8 press-inspired themes, an accent colour of your choice, 7 reading fonts
- Adjustable interface size and line spacing, focus mode
- 20 interface languages and variants

**Everyday use**
- Touch (long press) and mouse (right click) menus
- Optional refresh when the app opens
- Articles already downloaded stay readable offline
- OPML and JSON import/export

## 🚀 Quick start

1. Open the app.
2. Choose **Add a feed**, then pick a source in the library or paste a website address.
3. Select an article to read it.
4. Use **Refresh** to fetch new articles.

## 📲 Install

| Device | How |
|---|---|
| Android (Chrome) | menu ⋮ → *Install app* |
| iPhone, iPad (Safari) | Share → *Add to Home Screen* |
| Windows, Linux, ChromeOS (Chrome, Edge) | install icon in the address bar |
| macOS (Safari) | File → *Add to Dock* |

## ⌨️ Gestures and shortcuts

| Action | Shortcut |
|---|---|
| Action menu | long press or right click |
| Search | `/` |
| Next / previous article | `j` / `k` or `↓` / `↑` |
| Favourite | `s` |
| Focus mode | `f` |
| Delete | `Delete` |
| Close | `Esc` |
| Select several | `Ctrl`/`Shift` + click |

## 💾 Backup

Everything is stored in your browser. Clearing the site data erases it.

- **JSON export** keeps feeds, articles, favourites and labels.
- **OPML export** moves your feed list to another reader.

## 🔒 Privacy

Subscriptions and articles stay on your device. Many sites do not allow a web page to read their feed directly (CORS). In that case BeaRSS asks a public relay (allorigins, codetabs, rss2json), which then sees the address requested. Images and media are loaded from the publisher's servers.

You can use your own relay: deploy [`relais/worker.js`](relais/worker.js) as a Cloudflare Worker, set your site address in it, and paste the Worker address in *Settings*.

## 🛠 Troubleshooting

| Problem | What to try |
|---|---|
| A feed does not load | Try again later. Public relays are sometimes slow or down. |
| A feed fails repeatedly | BeaRSS looks for its new address. Otherwise remove it and add the website again. |
| An article is incomplete | Paywall or protected site: open the source. |
| The app looks out of date | Close it completely and reopen it while online. |

## 🗂 Project files

| File | Role |
|---|---|
| `index.html` | the application |
| `sw.js` | offline support |
| `manifest.webmanifest`, `icons/` | installation |
| `fonts/` | self-hosted fonts and their licences |
| `tools/check-feeds.py` | checks catalogue feed addresses |
| `.github/workflows/feeds.yml` | runs that check weekly and writes `feeds.json` |
| `relais/worker.js` | optional personal relay |

There is nothing to build: plain HTML, CSS and JavaScript, no dependencies. To run it locally: `python3 -m http.server`, then open `http://localhost:8000`.

## 🧭 Editorial line

The catalogue aims for a wide range of viewpoints and supports independent journalism. Far-right and fascist outlets are deliberately excluded. Sources and their names belong to their publishers; listing one implies no affiliation.

## 🤝 Contributing

Issues and pull requests are welcome, especially to report a broken feed or suggest a source.

## 📄 License

[MIT](LICENSE) © 2026 **maxibernz**. You may reuse the code; keep the copyright notice.
Fonts (Inter, Source Sans 3, Lora, Newsreader, Merriweather): SIL Open Font License.
Developed with the help of AI assistants.
