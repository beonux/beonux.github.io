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
copyright_year: "2026"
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
title: "Projet Beonux | Captures du bureau et essais sur portable"
description: "Beonux en bref : ce que fait le bureau Linux aujourd’hui, ce qui reste à prouver, de vraies captures 5K et le dossier de presse."
layout: "page"
nav_press: "true"
eyebrow: "Présentation du projet"
headline: "Regardez de près. Tout est là."
lead: "Beonux est un bureau Linux conçu autour de la personne qui l’utilise. Voici ce qui fonctionne, ce qu’il nous reste à prouver et de quoi raconter son histoire."
tour_label: "Visite guidée"
en_path: "/press/"
fr_path: "/fr/press/"
chapter_anchor: "preview"
chapter_cta: "Découvrir le projet"
---

<nav class="chapter-nav" aria-label="Sur cette page"><a href="#preview">Le bureau en marche</a><a href="#pilot">Un petit pilote</a><a href="#milestones">Avant un déploiement</a><a href="#partners">Presse et partenaires</a></nav>

<section class="guide-row" id="preview">
<h2>Le bureau en marche</h2>
<div class="chapter-copy article-body">

<p class="tagline">De vrais pixels. Un vrai bureau.</p>

Chaque image du bureau montre Beonux en marche, sans maquette. Ouvrez-les en grand et promenez-vous. Commencez par la [visite](/fr/tour/) ou la [démo 4K](https://cloudcdn.pro/beonux-shell/v1/images/demo-0.0.1.gif).

Le [code source](https://github.com/beonux) est public, de l’image système aux icônes. Vous pouvez aussi lire [comment nous avons fait les captures](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md).

</div>
</section>

<section class="guide-row" id="pilot">
<h2>Un petit pilote</h2>
<div class="chapter-copy article-body">

<p class="tagline">Une personne. Une vraie journée.</p>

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

Figure 1. Préparer un pilote - une personne essaie une tâche de tous les jours, et vous notez ses hésitations.

**Légende :** bleu : le point de départ; ambre : ce que la personne fait; gris : ce que vous gardez; trait plein : l’ordre.

**Termes et unités :** Pilote : un petit essai avant un déploiement.

</section>

<section class="guide-row" id="milestones">
<h2>Avant un déploiement</h2>
<div class="chapter-copy article-body">

<p class="tagline">Demandez des preuves. Nous aussi.</p>

Avant de confier Beonux à une équipe, cherchez une image signée et des résultats sur votre matériel. Il n’y en a pas encore.

Testez ensuite l’essentiel. Enregistrez un fichier, faites la mise à jour, revenez en arrière et rouvrez-le. La [liste des tests](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) détaille chaque étape.

</div>
</section>

<section class="guide-row" id="partners">
<h2>Presse et partenaires</h2>
<div class="chapter-copy article-body">

<p class="tagline">De quoi écrire votre article.</p>

Le [dossier de presse](https://github.com/beonux/beonux-press/tree/cbbbfe6e1f3b533009a2b45c0b055fb24a29baaf) contient les faits, le logo et un guide de test. Envie d’essayer Beonux sur votre matériel ? [Écrivez-nous](/fr/contact/) et dites-nous ce que vous voulez apprendre.

</div>
</section>
<section class="guide-row" id="method">
<h2>Nos méthodes</h2>
<div class="chapter-copy article-body">

<p class="tagline">De vraies captures. Des limites claires.</p>

Les six captures de 5 120 × 2 880 pixels proviennent d’une session Linux arm64 avec rendu logiciel. Le lanceur affichait des entrées de démonstration. La session ne disposait ni de réseau ni de périphérique audio.

L’image d’ouverture vient d’une autre session, avec un roman d’exemple, un gestionnaire de fichiers et un éditeur ajouté. L’ordinateur est dessiné et ne représente aucun modèle réel. Son écran est une vraie capture. Les fenêtres hors de l’écran en sont aussi, placées là où la rangée les met.

Ces vues montrent les commandes du bureau. Pour savoir si le Wi-Fi ou le son fonctionne sur votre ordinateur, consultez le [guide d’essai USB](/fr/live-usb/). Le [protocole de capture](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md) détaille le matériel virtuel et le rendu.

[Sebastien Rousseau](https://sebastienrousseau.com/) assure la maintenance du projet. La rédaction de ces guides a bénéficié d’une aide par IA. La relecture humaine de cette révision reste à faire avant publication.

</div>
</section>
