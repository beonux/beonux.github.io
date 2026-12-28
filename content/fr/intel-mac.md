---
name: "Beonux"
short_name: "BX"
author: "Beonux"
date: "2026-12-20"
updated: "2026-12-27"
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
ui_footer_note: "Code du site sous licence MIT ou Apache-2.0."
ui_explore_desktop: "Voir le bureau"
slug_platform: "platform"
slug_solutions: "solutions"
slug_pricing: "live-usb"
slug_contact: "contact"
title: "Linux sur Mac Intel | iMac, Mac mini et MacBook"
description: "Offrez une seconde vie à votre Mac Intel avec Linux. Trouvez votre modèle, vérifiez sa puce et essayez Beonux sans toucher à macOS."
layout: "page"
nav_pricing: ""
eyebrow: "Compatibilité Mac Intel"
headline: "Votre Mac Intel n’a pas dit son dernier mot."
lead: "Cet écran et ce clavier ont peut-être encore de belles années devant eux. Trouvez votre modèle, voyez quoi vérifier et essayez Beonux sans toucher à macOS."
tour_label: "Visite guidée"
en_path: "/intel-mac/"
fr_path: "/fr/intel-mac/"
chapter_anchor: "identify"
chapter_cta: "Identifier mon Mac"
nav_mac: "true"
---

<section class="guide-row" id="identify">
<h2>Intel ou puce Apple</h2>
<div class="chapter-copy article-body">

<p class="tagline">Deux clics pour savoir.</p>

Dans le menu Apple, choisissez À propos de ce Mac. Avec un processeur Intel, continuez. Avec une puce M, faites plutôt la [visite dans votre navigateur](/fr/tour/).

Beonux demande un processeur Intel compatible x86-64-v3. Notez le modèle et l’année : deux Mac du même nom peuvent être différents.

Le MacBook Air 13 pouces de 2019, [MacBookAir8,2](https://support.apple.com/fr-fr/102869), est sur notre liste. Nous n’avons pas encore de résultats pour son Wi-Fi, son audio ou sa veille.

</div>


```mermaid
flowchart TB
    accTitle: Vérifier un Mac Intel
    laptop["<b>Identifier le Mac</b><br/>Menu Apple, À propos"]:::ingress
    chip["<b>Vérifier le processeur</b><br/>Intel, avec x86-64-v3"]:::security
    lock["<b>Chercher une puce T2</b><br/>Elle autorise le démarrage"]:::security
    sound["<b>Tester chaque appareil</b><br/>Wi-Fi, son et veille"]:::control
    laptop --> chip --> lock --> sound
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
```

Figure 1. Vérifier un Mac Intel - trouvez le modèle, vérifiez ses deux puces, puis testez chaque appareil.

**Légende :** bleu : le point de départ; vert : un contrôle; ambre : un test à faire; trait plein : l’ordre.

**Termes et unités :** x86-64-v3 : les instructions du processeur dont Beonux a besoin. T2 : la puce Apple qui autorise le démarrage. Wi-Fi : votre réseau sans fil.

</section>

<section class="guide-row" id="t2">
<h2>Mac avec puce T2</h2>
<div class="chapter-copy article-body">

<p class="tagline">La puce qui garde la porte.</p>

Beaucoup de Mac de 2018 à 2020 ont une puce Apple T2. C’est elle qui autorise le démarrage. Dans Informations système, cherchez-la sous Contrôleur ou iBridge.

La recette de l’image USB prévoit un noyau et des pilotes T2. Votre Mac doit aussi autoriser le démarrage externe. Le résultat varie selon les modèles.

[Identifier un Mac T2 dans la liste Apple](https://support.apple.com/fr-fr/103265)

</div>
</section>

<section class="guide-row" id="desktop-mac">
<h2>iMac et Mac mini</h2>
<div class="chapter-copy article-body">

<p class="tagline">Grand écran. Petit boîtier. Nouveau départ.</p>

Sur iMac, commencez par l’écran : est-il net, et la luminosité répond-elle ? Sur Mac mini, branchez l’écran et les enceintes de tous les jours.

Mettez-le en veille, puis réveillez-le. Notez l’année, le processeur et ce qui a marché.

</div>
</section>

<section class="guide-row" id="test">
<h2>Avant l’installation</h2>
<div class="chapter-copy article-body">

<p class="tagline">Offrez-lui une journée ordinaire.</p>

Démarrer, c’est le plus facile. Écrivez un message, passez un appel et regardez une vidéo au casque. Fermez le capot entre deux tâches.

Prenez une clé USB de rechange et laissez macOS tranquille. S’il manque quelque chose, notez le modèle et [dites-le-nous](/fr/contact/).

[Préparer la clé USB live](/fr/live-usb/)

</div>
</section>
