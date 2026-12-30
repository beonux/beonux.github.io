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
title: "Dossier de presse Beonux | Faits, images et auteur"
description: "Pour les journalistes et partenaires : ce qu’est le bureau Linux Beonux, qui le fait, son prix, ses licences, de vraies captures 5K et le dossier."
layout: "page"
nav_press: "true"
eyebrow: "Presse et partenaires"
headline: "Beonux en quelques faits."
lead: "Ce que c’est, qui le fait, ce qu’il coûte et où trouver de vraies images. Vous pouvez tout citer librement."
tour_label: "Visite guidée"
en_path: "/press/"
fr_path: "/fr/press/"
chapter_anchor: "preview"
chapter_cta: "Découvrir le projet"
---

<nav class="chapter-nav" aria-label="Sur cette page"><a href="#facts">L’essentiel</a><a href="#preview">Le bureau en marche</a><a href="#pilot">Un premier essai</a><a href="#milestones">Avant un déploiement</a><a href="#partners">Presse et partenaires</a></nav>

<section class="guide-row comparison" id="facts">
<h2>L’essentiel</h2>
<div class="chapter-copy article-body">

<p class="tagline">Beonux en une minute.</p>

<table>
<caption>Beonux en bref</caption>
<thead><tr><th scope="col">Question</th><th scope="col">Réponse</th></tr></thead>
<tbody>
<tr><th scope="row">Qu’est-ce que c’est ?</th><td>Un bureau Linux où les fenêtres se suivent dans une longue rangée et gardent leur largeur</td></tr>
<tr><th scope="row">Pour qui ?</th><td>Ceux qui gardent beaucoup de fenêtres ouvertes, sur PC ou Mac Intel</td></tr>
<tr><th scope="row">Prix</th><td>Gratuit</td></tr>
<tr><th scope="row">Version</th><td>0.0.1, nommée Prodigy</td></tr>
<tr><th scope="row">Auteur</th><td><a href="https://sebastienrousseau.com/">Sebastien Rousseau</a>, qui assure la maintenance du projet</td></tr>
<tr><th scope="row">Licence</th><td>Nos logiciels sont libres : MIT ou Apache-2.0 pour la plupart de notre code. Le gestionnaire de fenêtres et Aperçu sont sous GPL 3.0 ou ultérieure. Les icônes, le logo et le nom sont protégés, tous droits réservés. Les polices et les logiciels inclus gardent leurs licences.</td></tr>
<tr><th scope="row">Bases</th><td>Les paquets d’Arch Linux, le noyau de CachyOS et notre gestionnaire de fenêtres, dont la rangée défilante suit <a href="https://github.com/niri-wm/niri">niri</a></td></tr>
<tr><th scope="row">Durée de suivi</th><td>Pas encore fixée</td></tr>
<tr><th scope="row">Contact presse</th><td><a href="mailto:press@beonux.com">press@beonux.com</a></td></tr>
</tbody>
</table>

</div>
</section>

<section class="guide-row" id="preview">
<h2>Le bureau en marche</h2>
<div class="chapter-copy article-body">

<p class="tagline">De vraies captures, en taille réelle.</p>

Les captures en taille réelle montrent Beonux en marche. Les fenêtres animées de l’accueil et du film de la visite sont dessinées : publiez plutôt les captures. Commencez par la [visite](/fr/tour/) ou la [démo 4K](https://cloudcdn.pro/beonux-shell/v1/images/demo-0.0.1.gif).

Le [code source](https://github.com/beonux) est public, de l’image système aux icônes. Vous pouvez aussi lire [comment nous avons fait les captures](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md).

</div>
</section>

<section class="guide-row" id="pilot">
<h2>Un premier essai</h2>
<div class="chapter-copy article-body">

<p class="tagline">Essayez d’abord avec une seule personne.</p>

Choisissez quelqu’un qui garde beaucoup de fenêtres ouvertes. Donnez-lui une machine et une tâche de tous les jours. Puis observez, et notez chaque hésitation.

</div>


```mermaid
flowchart TB
    accTitle: Préparer un pilote
    laptop["<b>Choisir une machine</b><br/>Une personne, une machine"]:::ingress
    window["<b>Tester une tâche</b><br/>Une tâche de tous les jours"]:::control
    note["<b>Noter le résultat</b><br/>Notez chaque hésitation"]:::storage
    laptop --> window --> note
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. Préparer un essai - une personne essaie une tâche de tous les jours, et vous notez ses hésitations.

**Légende :** bleu : le point de départ; ambre : ce que la personne fait; gris : ce que vous gardez; trait plein : l’ordre.

**Termes et unités :** Pilote : un petit essai avant un déploiement.

</section>

<section class="guide-row" id="milestones">
<h2>Avant un déploiement</h2>
<div class="chapter-copy article-body">

<p class="tagline">Quoi vérifier avant de le confier à une équipe.</p>

Avant de confier Beonux à une équipe, testez-le sur votre matériel exact. C’est une première version, sans durée de suivi pour l’instant.

Testez ensuite l’essentiel. Enregistrez un fichier, faites la mise à jour, revenez en arrière et rouvrez-le. La [liste des tests](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) détaille chaque étape.

</div>
</section>

<section class="guide-row" id="partners">
<h2>Presse et partenaires</h2>
<div class="chapter-copy article-body">

<p class="tagline">Le logo, les faits et un guide de test.</p>

Le [dossier de presse](https://github.com/beonux/beonux-press/tree/c9e8360d1976939294c60da06d5adba9d24b2fe9) contient les faits, le logo et un guide de test. Envie d’essayer Beonux sur votre matériel ? [Écrivez-nous](/fr/contact/) et dites-nous ce que vous voulez apprendre.

</div>
</section>
<section class="guide-row" id="method">
<h2>Nos méthodes</h2>
<div class="chapter-copy article-body">

<p class="tagline">Comment nous avons fait les images et les guides.</p>

Les six captures de 5 120 × 2 880 pixels proviennent d’une session Linux arm64 avec rendu logiciel. Le lanceur affichait des entrées de démonstration. La session ne disposait ni de réseau ni de périphérique audio.

Les fenêtres animées de l’accueil et du film de la visite sont dessinées. Elles contiennent des textes d’exemple, et des photos et un film que chacun peut réutiliser. Le portable et l’écran sont dessinés aussi, et ne représentent aucun modèle réel.

Ces vues montrent les commandes du bureau. Pour savoir si le Wi-Fi ou le son fonctionne sur votre ordinateur, consultez le [guide d’essai USB](/fr/live-usb/). Le [protocole de capture](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md) détaille le matériel virtuel et le rendu.

[Sebastien Rousseau](https://sebastienrousseau.com/) assure la maintenance du projet. La rédaction de ces guides a bénéficié d’une aide par IA.

</div>
</section>
<section class="guide-row comparison" id="credits">
<h2>Crédits photo</h2>
<div class="chapter-copy article-body">

<p class="tagline">Merci aux photographes.</p>

Onze photographes ont offert à tous les photos de ce site. La licence, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), ne demande aucune mention. Nous les nommons parce que ce travail est le leur.

<table>
<caption>Qui a pris les photos</caption>
<thead><tr><th scope="col">Photographe</th><th scope="col">Photo</th><th scope="col">Où la voir</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="https://unsplash.com/@teddykelley">Teddy Kelley</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Dog_Adventures_in_Nature_%28Unsplash%29.jpg" lang="en">Dog Adventures in Nature</a></td><td>Fond d’écran : Barque</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@jplenio">Johannes Plenio</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Johannes_Plenio_2017-05-24_%28Unsplash_qkfxBc2NQ18%29.jpg">Photo sans titre</a></td><td>Fond d’écran : Ponton</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@hannes_wolf">Hannes Wolf</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Peacocking_%28Unsplash%29.jpg" lang="en">Peacocking</a></td><td>Fond d’écran : Paon</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@brisch27">Brigitta Schneiter</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Morning_mood_1_%28Unsplash%29.jpg" lang="en">Morning mood</a></td><td>Fond d’écran : Sommet</td></tr>
<tr><th scope="row">StockSnap</th><td><a href="https://pixabay.com/photos/blue-umbrella-parachute-2602906/" lang="en">Blue umbrella parachute</a></td><td>Fond d’écran : Ballon</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@danielacuevas">Daniela Cuevas</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Cappadocia,_Turkey,_2015-06-09_%28Unsplash%29.jpg" lang="en">Cappadocia</a></td><td>Fenêtre du navigateur et film</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@vingtcent">Vincent Guth</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Vincent_Guth_2016_%28Unsplash%29.jpg" lang="en">Vincent Guth 2016</a></td><td>Film du lecteur vidéo</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@thkelley">Thomas Kelley</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Hot_air_balloon_in_mountains_%28Unsplash%29.jpg" lang="en">Hot air balloon in mountains</a></td><td>Film du lecteur vidéo</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@sgabriel">Sebastien Gabriel</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Hot_air_balloon_%28Unsplash%29.jpg" lang="en">Hot air balloon</a></td><td>Fenêtre du navigateur et film</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@joemania">Joe Mania</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Desert_Dunes_%28Unsplash%29.jpg" lang="en">Desert Dunes</a></td><td>Fenêtre du navigateur</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@ecasap">Elaine Casap</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Solo_Adventures_in_the_Desert_%28Unsplash%29.jpg" lang="en">Solo Adventures in the Desert</a></td><td>Fenêtre du navigateur</td></tr>
</tbody>
</table>

Nous avons recadré et recoloré les fonds d’écran. Les photographes ne participent pas à Beonux et ne le recommandent pas. Le sixième fond, Lumière dorée, est notre propre dessin. Le [registre complet](https://github.com/beonux/beonux-wallpapers/blob/d917b37918f9ed52d228e29c0875e0812085318f/CREDITS.md) donne la date et la preuve pour chaque fond.

</div>
</section>
