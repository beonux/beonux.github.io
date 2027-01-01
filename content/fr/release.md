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
share_alt: "Un ordinateur portable et un grand écran côte à côte, tous deux sous Beonux"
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
description: "Téléchargez Beonux 0.0.1, un bureau Linux gratuit pour PC et Mac Intel. Un seul fichier : vérifiez sa signature et essayez-le sur clé USB."
software: "true"
layout: "page"
nav_release: "true"
nav_platform: ""
eyebrow: "Version 0.0.1 (Prodigy)"
headline: "Téléchargez Beonux."
lead: "C’est gratuit. Vérifiez que le fichier vient de nous, puis écrivez-le sur une clé USB."
tour_label: "Visite guidée"
en_path: "/release/"
fr_path: "/fr/release/"
chapter_anchor: "media"
chapter_cta: "Obtenir le fichier"
---

<section class="guide-row" id="media">
<h2>Obtenir le fichier</h2>
<div class="chapter-copy article-body">

<p class="tagline">Un seul fichier. Rien à choisir.</p>

Le fichier est `beonux-v0.0.1.raw.xz`. Il est fait pour :

- les PC avec une puce Intel Core de 2013 ou plus récente
- les PC avec un AMD Ryzen
- les [Mac Intel](/fr/intel-mac/) de fin 2013 ou plus récents (pas encore essayés)

Les cartes NVIDIA ne sont pas encore prises en charge.

[Télécharger depuis GitHub](https://github.com/beonux/beonux-core/releases/download/v0.0.1/beonux-v0.0.1.raw.xz). Prenez aussi [`SHA256SUMS`](https://github.com/beonux/beonux-core/releases/download/v0.0.1/SHA256SUMS). Il contient le code de chaque fichier, pour vérifier le vôtre.

Votre machine virtuelle demande un .iso ? Prenez plutôt `beonux-v0.0.1.iso.xz` : c’est le même fichier sous un autre nom.

Décompressez-le : vous obtenez un seul fichier, `beonux-v0.0.1.iso`. Choisissez-le comme image disque, et choisissez UEFI. Ce que vous y changez disparaît quand vous éteignez la machine.

Un doute sur votre ordinateur ? [Voyez ce qu’il lui faut](/fr/live-usb/#hardware).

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

Le code ne le dit pas. Notre signature, si. Il vous faut GnuPG, un logiciel gratuit présent sur la plupart des Linux. Prenez aussi [`SHA256SUMS.asc`](https://github.com/beonux/beonux-core/releases/download/v0.0.1/SHA256SUMS.asc) et [notre clé](https://github.com/beonux/beonux-core/blob/540e8de3134329e393188ea73d00f76b8ad82179/mkosi.extra/usr/share/beonux/keys/beonux-release.pub).

Mettez tous les fichiers dans un même dossier. Sur Linux, ouvrez-y un terminal et tapez :

```sh
gpg --import beonux-release.pub
gpg --verify SHA256SUMS.asc SHA256SUMS
sha256sum --ignore-missing -c SHA256SUMS
```

La réponse à la deuxième ligne nomme une clé. Son empreinte doit être celle-ci, que notre [manuel](https://github.com/beonux/beonux-wiki/blob/0ceb0c50fe39e368e99a2e336a7920400046f1af/content/fr/installation.md) montre aussi :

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
    download["<b>Obtenir le fichier</b><br/>Prenez SHA256SUMS et son .asc"]:::ingress
    shield["<b>Vérifier la signature</b><br/>En cas d’échec, arrêtez"]:::security
    usb["<b>Écrire sur la clé</b><br/>Cette étape efface la clé"]:::control
    download --> shield --> usb
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
```

Figure 1. De l’image à la clé USB - vérifiez la signature avant d’écrire sur la clé, et arrêtez-vous si elle échoue.

**Légende :** bleu : ce que vous téléchargez; vert : un contrôle; ambre : une étape qui modifie la clé; trait plein : l’ordre.

**Termes et unités :** SHA-256 : une empreinte du fichier. .asc : le fichier de notre signature. USB : la clé qui démarre votre ordinateur.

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

La [liste des tests](https://github.com/beonux/beonux-core/blob/e42d34ae2e7c83e36478153ef6f44c7c6c7c746f/docs/RELEASE-CHECKS.md) montre chaque test de cette version, et ceux qui restent ouverts.

Les fenêtres de l’accueil et du film sont de vraies images de Beonux. Le film les anime.

</div>
</section>
