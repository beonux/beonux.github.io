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
title: "Essayer Beonux Linux sur clé USB, sur PC ou Mac Intel"
description: "Essayez le bureau Linux Beonux depuis une clé USB. Votre système reste sur son disque. Voyez ce qu’il faut, quoi vérifier et par où commencer."
layout: "page"
nav_pricing: "true"
eyebrow: "Premier démarrage"
headline: "Essayez d’abord. Adoptez ensuite."
lead: "Démarrez Beonux depuis une clé USB et servez-vous-en pour de vrai. Votre système habituel reste sur son disque. Pour l’instant, faites la visite en ligne ou créez une image de test sous Linux."
tour_label: "Visite guidée"
en_path: "/live-usb/"
fr_path: "/fr/live-usb/"
chapter_anchor: "hardware"
chapter_cta: "Vérifier votre matériel"
---

<nav class="chapter-nav" aria-label="Sur cette page"><a href="#test">Par où commencer</a><a href="#hardware">Configuration requise</a><a href="#usb">La clé USB</a><a href="#desktop">Votre première session live</a><a href="#install">Sur un disque de test</a></nav>

<section class="guide-row" id="test">
<h2>Par où commencer</h2>
<div class="chapter-copy article-body">

<p class="tagline">D’abord un clic. Ensuite une clé.</p>

Commencez par la [visite du bureau](/fr/tour/). Elle s’ouvre dans votre navigateur et prend quelques minutes.

Envie d’aller plus loin ? Prenez une machine virtuelle, puis un PC de test. La session live permet d’utiliser le bureau avant toute installation.

</div>
</section>

<section class="guide-row comparison" id="hardware">
<h2>Configuration requise</h2>
<div class="chapter-copy article-body">

<p class="tagline">Trouvez la bonne version.</p>

<table>
<caption>Quelle image USB pour votre ordinateur</caption>
<thead><tr><th scope="col">Profil</th><th scope="col">Matériel visé</th><th scope="col">À vérifier</th></tr></thead>
<tbody>
<tr><th scope="row">x86-64-v3</th><td>PC Intel ou AMD compatible</td><td>Fonctions du CPU et UEFI</td></tr>
<tr><th scope="row">znver4</th><td>AMD Zen 4 et Zen 5</td><td>Modèle exact et partie graphique</td></tr>
<tr><th scope="row"><a href="/fr/intel-mac/">Mac Intel</a></th><td>Essai selon le modèle</td><td>Démarrage externe, clavier, stockage, Wi-Fi et son</td></tr>
</tbody>
</table>

Un processeur compatible est un bon signe, pas une promesse. Les Mac T2 demandent des pilotes en plus. Les puces Apple demandent un système conçu pour une autre architecture.

</div>
</section>

<section class="guide-row" id="desktop-pc">
<h2>PC de bureau et portables</h2>
<div class="chapter-copy article-body">

<p class="tagline">Le vrai test, c’est votre bureau.</p>

Branchez les écrans, les enceintes et le réseau de tous les jours. Faites glisser une fenêtre d’un écran à l’autre. Le texte est-il net ? Le son sort-il au bon endroit ?

Sur un portable, débranchez le chargeur. Fermez le capot, prenez un café, rouvrez. Le Wi-Fi devrait vous attendre.

</div>
</section>

<section class="guide-row" id="usb">
<h2>La clé USB</h2>
<div class="chapter-copy article-body">

<p class="tagline">Une clé. Un tout autre bureau.</p>

Une image ISO contient un système complet dans un seul fichier. Un outil la copie sur une clé, et votre ordinateur peut démarrer dessus. Cette opération efface toute la clé.

Il n’y a pas encore d’image signée. [Me prévenir quand c’est prêt](/fr/release/#notify). Sous Linux, vous pouvez aussi [créer une image de test](https://github.com/beonux/beonux-iso/blob/d101b9e877a793cf053efbadc510e531155a547d/docs/LIVE-ISO.md) dès maintenant.

Le moment venu, [vérifiez sa signature](/fr/release/#verify). Dans Fedora Media Writer, choisissez le fichier image, puis votre clé d’après sa taille. Débranchez d’abord les autres disques.

</div>
</section>

<section class="guide-row" id="desktop">
<h2>Votre première session live</h2>
<div class="chapter-copy article-body">

<p class="tagline">Regardez partout. Rien n’est définitif.</p>

Choisissez la clé dans le menu de démarrage. Fermez la fenêtre d’installation : le bureau est à vous. Ouvrez une appli, lancez un morceau, baissez la lumière.

Laissez vos disques internes démontés. Beonux contient un contrôle du son, du Wi-Fi, de la luminosité et de la veille. Notez ce qui manque.

</div>


```mermaid
flowchart TB
    accTitle: La première session live
    power["<b>Démarrer sur la clé</b><br/>Dans le menu de démarrage"]:::ingress
    desktop["<b>Essayer le bureau</b><br/>Une appli, un morceau"]:::control
    note["<b>Noter ce qui manque</b><br/>Son, Wi-Fi, lumière et veille"]:::storage
    power --> desktop --> note
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. La première session live - démarrez sur la clé, essayez le bureau et notez ce qui manque.

**Légende :** bleu : le point de départ; ambre : ce que vous faites; gris : ce que vous gardez; trait plein : l’ordre.

**Termes et unités :** Live : un système qui tourne depuis la clé. Wi-Fi : votre réseau sans fil.

</section>

<section class="guide-row" id="install">
<h2>Sur un disque de test</h2>
<div class="chapter-copy article-body">

<p class="tagline">Un disque entier. Choisissez-le bien.</p>

L’installateur prend tout un disque et efface son contenu. Il ne peut pas le partager avec Windows ou macOS. Utilisez un disque de rechange et faites une sauvegarde.

Lancez `beonux-install --detect` pour voir votre matériel. Relisez deux fois le nom et la taille du disque avant de confirmer.

[Transmettre un résultat](/fr/contact/) · [Comprendre le démarrage A/B](/fr/platform/)

</div>
</section>
