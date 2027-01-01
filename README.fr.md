# 📰 BeaRSS

[English](README.md) · **Français**

Un lecteur RSS/Atom léger, privé et installable, pour téléphones, tablettes et grands écrans, avec un catalogue de plus de 850 sources du monde entier. Sans compte, sans publicité, sans pistage.

![Version](https://img.shields.io/badge/version-0.1.0-blue) ![Licence](https://img.shields.io/badge/licence-MIT-green) ![PWA](https://img.shields.io/badge/PWA-installable-purple)

**Essayer :** https://maxibernz.github.io/bearss/

![Aperçu de BeaRSS](docs/screenshot.png)

> **État :** 0.1.0, première version. Des défauts sont possibles : signalez-les.

## 📚 Sommaire

[Le RSS, c'est quoi ?](#-le-rss-cest-quoi-) · [Fonctions](#-fonctions) · [Premiers pas](#-premiers-pas) · [Installer](#-installer) · [Raccourcis](#-gestes-et-raccourcis) · [Sauvegarde](#-sauvegarde) · [Vie privée](#-vie-privée) · [En cas de souci](#-en-cas-de-souci) · [Fichiers](#-fichiers-du-projet) · [Licence](#-licence)

## 📡 Le RSS, c'est quoi ?

Beaucoup de sites publient un *flux* : la liste de leurs derniers articles. Un lecteur RSS réunit les flux que vous choisissez au même endroit, par date, sans algorithme de recommandation.

## ✨ Fonctions

**Trouver des sources**
- Catalogue de presse, magazines, blogs et organisations, filtrable par pays, continent, thème et langue
- Ajout de n'importe quel site : BeaRSS cherche son flux
- Les sources sans flux connu gardent un lien vers leur site

**Organiser**
- Abonnements classés par thème, par continent et pays, ou dans vos dossiers
- Libellés : des recherches par mots-clés qui rassemblent les articles de tous vos flux
- Favoris, filtres « non lus » et « aujourd'hui », recherche, actions groupées

**Lire**
- Article complet dans l'application, quand le site l'autorise
- Contenu au choix : titres seuls, texte, ou texte avec photos, audio et vidéo
- 8 thèmes inspirés de la presse, couleur d'accent au choix, 7 polices de lecture
- Taille de l'interface et densité réglables, mode lecture
- 20 langues et variantes d'interface

**Au quotidien**
- Menus au toucher (appui long) et à la souris (clic droit)
- Actualisation à l'ouverture (facultative)
- Les articles déjà téléchargés restent lisibles hors ligne
- Import et export OPML et JSON

## 🚀 Premiers pas

1. Ouvrez l'application.
2. Choisissez **Ajouter un flux**, puis une source de la bibliothèque ou collez l'adresse d'un site.
3. Touchez un article pour le lire.
4. **Actualiser** relève les nouveaux articles.

## 📲 Installer

| Appareil | Comment |
|---|---|
| Android (Chrome) | menu ⋮ → *Installer l'application* |
| iPhone, iPad (Safari) | Partager → *Sur l'écran d'accueil* |
| Windows, Linux, ChromeOS (Chrome, Edge) | icône d'installation dans la barre d'adresse |
| macOS (Safari) | Fichier → *Ajouter au Dock* |

## ⌨️ Gestes et raccourcis

| Action | Raccourci |
|---|---|
| Menu d'actions | appui long ou clic droit |
| Rechercher | `/` |
| Article suivant / précédent | `j` / `k` ou `↓` / `↑` |
| Favori | `s` |
| Mode lecture | `f` |
| Effacer | `Suppr` |
| Fermer | `Échap` |
| Sélection multiple | `Ctrl`/`Maj` + clic |

## 💾 Sauvegarde

Tout est enregistré dans votre navigateur. Effacer les données du site supprime tout.

- **L'export JSON** garde les flux, articles, favoris et libellés.
- **L'export OPML** transfère votre liste de flux vers un autre lecteur.

## 🔒 Vie privée

Vos abonnements et articles restent sur votre appareil. Beaucoup de sites n'autorisent pas une page web à lire directement leur flux (règle « CORS »). BeaRSS passe alors par un relais public (allorigins, codetabs, rss2json), qui voit l'adresse demandée. Les images et médias sont chargés depuis les serveurs des éditeurs.

Vous pouvez utiliser votre propre relais : déployez [`relais/worker.js`](relais/worker.js) comme Worker Cloudflare, indiquez-y l'adresse de votre site, puis collez l'adresse du Worker dans les *Réglages*.

## 🛠 En cas de souci

| Problème | À essayer |
|---|---|
| Un flux ne se charge pas | Réessayez plus tard. Les relais publics sont parfois lents ou en panne. |
| Un flux échoue à répétition | BeaRSS cherche sa nouvelle adresse. Sinon, supprimez-le et rajoutez le site. |
| Un article est incomplet | Abonnement ou site protégé : ouvrez la source. |
| L'application semble ancienne | Fermez-la complètement et rouvrez-la en étant connecté. |

## 🗂 Fichiers du projet

| Fichier | Rôle |
|---|---|
| `index.html` | l'application |
| `sw.js` | fonctionnement hors ligne |
| `manifest.webmanifest`, `icons/` | installation |
| `fonts/` | polices hébergées avec l'application, et leurs licences |
| `tools/check-feeds.py` | vérifie les adresses de flux du catalogue |
| `.github/workflows/feeds.yml` | lance la vérification chaque semaine et écrit `feeds.json` |
| `relais/worker.js` | relais personnel facultatif |

Rien à compiler : HTML, CSS et JavaScript, sans dépendances. En local : `python3 -m http.server`, puis ouvrez `http://localhost:8000`.

## 🧭 Ligne éditoriale

Le catalogue vise une large diversité de points de vue et soutient le journalisme indépendant. Les médias d'extrême droite et fascistes sont volontairement exclus. Les sources et leurs noms appartiennent à leurs éditeurs ; leur présence n'implique aucune affiliation.

## 🤝 Contribuer

Les signalements (« Issues ») et propositions sont bienvenus, surtout pour un flux cassé ou une source à ajouter.

## 📄 Licence

[MIT](LICENSE) © 2026 **maxibernz**. Vous pouvez réutiliser le code en conservant la mention de droit d'auteur.
Polices (Inter, Source Sans 3, Lora, Newsreader, Merriweather) : SIL Open Font License.
Développé avec l'aide d'assistants IA.
