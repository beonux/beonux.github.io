---
name: "Beonux"
short_name: "BX"
author: "Beonux"
date: "2026-12-20"
updated: "2026-12-28"
news_publication_date: "2026-12-20"
language: "fr"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
schema: "page"
changefreq: "weekly"
copyright_year: "2026 - 2027"
form_origin: ""
locale_path: "/fr/"
base_path: "/"
site_path: "/"
share_alt: "Les thèmes Dusk et Porcelain dans les réglages du bureau Beonux"
site_url: "https://beonux.com/"
en_current: ""
fr_current: " aria-current=\"true\""
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Porcelain"
label_theme_dark: "Dusk"
ui_skip_link: "Aller au contenu"
ui_platform: "Cœur"
ui_solutions: "Changer d’OS"
ui_pricing: "Essayer"
ui_press: "Projet et presse"
ui_contact: "Participer"
ui_primary: "Navigation"
ui_platform_2: "Cœur"
ui_platform_tour: "Tour OS"
ui_solutions_2: "Bureau"
ui_by_team: "Matériel"
ui_talk_to_us: "Télécharger"
ui_feeds: "Flux"
ui_json_feed: "Flux JSON"
ui_sitemap: "Plan du site"
ui_built_with: "Fait avec"
ui_static_site_generator: "Static Site Generator"
ui_made_with_ssg: "Fait avec SSG"
ui_footer_note: "Code sous licence MIT ou Apache-2.0."
ui_explore_desktop: "Voir le bureau"
slug_platform: "platform"
slug_solutions: "solutions"
slug_pricing: "live-usb"
slug_contact: "contact"
title: "Télécharger Beonux 0.0.1 | Bureau Linux gratuit"
description: "Téléchargez Beonux 0.0.1, un bureau Linux gratuit pour PC et Mac Intel. Choisissez votre version, vérifiez sa signature et essayez-la sur clé USB."
software: "true"
layout: "page"
nav_release: "true"
nav_platform: ""
eyebrow: "Version 0.0.1 (Prodigy)"
headline: "Téléchargez Beonux."
lead: "C’est gratuit. Choisissez la version de votre processeur, vérifiez que le fichier vient de nous, puis écrivez-le sur une clé USB."
tour_label: "Visite guidée"
en_path: "/release/"
fr_path: "/fr/release/"
chapter_anchor: "media"
chapter_cta: "Choisir ma version"
---

<section class="guide-row comparison" id="media">
<h2>Choisir ma version</h2>
<div class="chapter-copy article-body">

<p class="tagline">Deux fichiers. Votre processeur décide.</p>

<table>
<caption>Quel fichier télécharger</caption>
<thead><tr><th scope="col">Version</th><th scope="col">À choisir pour</th></tr></thead>
<tbody>
<tr><th scope="row">x86-64-v3</th><td>Un PC avec une puce Intel Core de 2013 ou plus récente, un PC avec un AMD Ryzen, ou un <a href="/fr/intel-mac/">Mac Intel</a> de fin 2013 ou plus récent (pas encore essayé)</td></tr>
<tr><th scope="row">znver4</th><td>Un PC avec une puce AMD Zen 4 ou Zen 5</td></tr>
</tbody>
</table>

[Télécharger depuis GitHub](https://github.com/beonux/beonux-core/releases/latest). Prenez aussi `SHA256SUMS`. Il contient le code de chaque fichier, pour vérifier le vôtre.

Un doute sur votre puce AMD ? La version x86-64-v3 marche dans les deux cas. [Voyez ce qu’il faut à votre ordinateur](/fr/live-usb/#hardware).

</div>
</section>

<section class="guide-row" id="verify">
<h2>Vérifier une image</h2>
<div class="chapter-copy article-body">

<p class="tagline">Assurez-vous que le fichier vient de nous.</p>

<h3>Est-il arrivé entier ?</h3>

Chaque fichier a un code, son SHA-256. Si le fichier change, le code change aussi. Le vôtre doit être celui de la ligne de votre fichier dans `SHA256SUMS`.

1. Ouvrez PowerShell sous Windows, ou Terminal sur un Mac.
2. Tapez `Get-FileHash` sous Windows, ou `shasum -a 256` sur un Mac, puis une espace.
3. Glissez le fichier dans la fenêtre et appuyez sur Entrée.

Windows écrit les lettres en majuscules, le Mac non. Cela ne change rien.

<h3>Vient-il de nous ?</h3>

Le code ne le dit pas. Notre signature, si. Il vous faut GnuPG, un logiciel gratuit présent sur la plupart des Linux. Sur la page de téléchargement, prenez aussi `SHA256SUMS.asc` et [notre clé](https://github.com/beonux/beonux-core/blob/540e8de3134329e393188ea73d00f76b8ad82179/mkosi.extra/usr/share/beonux/keys/beonux-release.pub).

Mettez tous les fichiers dans un même dossier. Sur Linux, ouvrez-y un terminal et tapez :

```sh
gpg --import beonux-release.pub
gpg --verify SHA256SUMS.asc SHA256SUMS
sha256sum --ignore-missing -c SHA256SUMS
```

La réponse à la deuxième ligne nomme une clé. Son empreinte doit être celle-ci, que notre [manuel](https://github.com/beonux/beonux-wiki/blob/edd0931175325480740b91d9711089a157fac7c5/content/fr/installation.md) montre aussi :

```text
E6A8 C8FD EBD4 A081 C22C
58F9 6BA7 11AF 81E1 56AE
```

GnuPG prévient aussi qu’il ne connaît pas encore cette clé. C’est normal.

Sous Windows ou sur un Mac, les deux premières lignes suffisent, car vous avez déjà vérifié le code.

**L’un d’eux est faux ? Arrêtez-vous là.** N’utilisez pas le fichier, et [dites-le-nous](/fr/contact/). Si tout va bien, [préparez la clé USB](/fr/live-usb/#usb).

</div>


```mermaid
flowchart TB
    accTitle: De l’image à la clé USB
    download["<b>Obtenir l’ISO</b><br/>Prenez SHA256SUMS et son .asc"]:::ingress
    shield["<b>Vérifier la signature</b><br/>En cas d’échec, arrêtez"]:::security
    usb["<b>Écrire sur la clé</b><br/>Cette étape efface la clé"]:::control
    download --> shield --> usb
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
```

Figure 1. De l’image à la clé USB - vérifiez la signature avant d’écrire sur la clé, et arrêtez-vous si elle échoue.

**Légende :** bleu : ce que vous téléchargez; vert : un contrôle; ambre : une étape qui modifie la clé; trait plein : l’ordre.

**Termes et unités :** ISO : un fichier qui contient tout un système. SHA-256 : une empreinte du fichier. .asc : le fichier de notre signature. USB : la clé qui démarre votre ordinateur.

</section>

<section class="guide-row" id="support">
<h2>Suivi</h2>
<div class="chapter-copy article-body">

<p class="tagline">Gratuit et tout nouveau. Gardez un second ordinateur.</p>

La version 0.0.1 (Prodigy) est notre toute première. Nous n’avons pas encore fixé de durée de suivi : ne faites pas de Beonux votre seul ordinateur.

Si quelque chose ne marche pas, [dites-le-nous](/fr/contact/). Pour partir, voyez [comment revenir en arrière](/fr/live-usb/#return).

</div>
</section>

<section class="guide-row" id="notify">
<h2>Suivre les nouvelles versions</h2>
<div class="chapter-copy article-body">

<p class="tagline">Deux façons, sans nous donner votre e-mail.</p>

- **Dans un lecteur de flux :** ajoutez le [flux des versions](https://github.com/beonux/beonux-core/releases.atom).
- **Sur GitHub :** connectez-vous, ouvrez la [page des versions](https://github.com/beonux/beonux-core/releases), puis choisissez Watch, Custom et Releases. GitHub vous préviendra.

</div>
</section>

<section class="guide-row" id="evidence">
<h2>Ce qui a été testé</h2>
<div class="chapter-copy article-body">

<p class="tagline">Voyez ce qui a réussi, et ce qui reste ouvert.</p>

La [liste des tests](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) montre chaque test de cette version, et ceux qui restent ouverts.

Les [captures 5K](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md) viennent d’un bureau en marche. Les fenêtres animées de l’accueil et du film de la visite sont dessinées, avec des contenus d’exemple.

</div>
</section>
