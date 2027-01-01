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
title: "Sécurité de Beonux Linux | Mises à jour et récupération"
description: "Découvrez comment Beonux protège les fichiers du système, prépare chaque mise à jour dans une seconde copie et garde vos documents à part."
layout: "page"
nav_platform: "true"
eyebrow: "Architecture système"
headline: "Vos fichiers ici. Le système là."
lead: "Beonux garde ses fichiers en lecture seule et installe chaque mise à jour dans une seconde copie. Vos documents ne bougent pas."
tour_label: "Visite guidée"
en_path: "/platform/"
fr_path: "/fr/platform/"
chapter_anchor: "update"
chapter_cta: "Voir comment se passe une mise à jour"
---

<nav class="chapter-nav" aria-label="Sur cette page"><a href="#update">Mises à jour du système</a><a href="#daily">Système en lecture seule</a><a href="#storage">Stockage</a><a href="#processors">Votre processeur</a><a href="#ssh">SSH post-quantique</a><a href="#rust">Écrit en Rust</a><a href="#inspect">Examinez votre machine</a></nav>

<section class="guide-row" id="update">
<h2>Mises à jour du système</h2>
<div class="chapter-copy article-body">

<p class="tagline">Rien ne change sans vous.</p>

La mise à jour s’installe à côté de la version que vous utilisez. Rien ne change avant le redémarrage. Beonux n’en installe une que si vous le demandez.

La version 0.0.1 est la première : il n’y a pas encore de mise à jour.

</div>

</section>

<section class="guide-row" id="daily">
<h2>Système en lecture seule</h2>
<div class="chapter-copy article-body">

<p class="tagline">Essayez tout. Le système ne bouge pas.</p>

Installez, supprimez, essayez. Une app ordinaire ne peut pas réécrire les fichiers protégés du système. Vos outils changent, les fondations restent.

Elle peut toujours modifier les documents de votre compte. Gardez une copie de tout ce qui compte.

</div>
</section>

<section class="guide-row" id="storage">
<h2>Stockage</h2>
<div class="chapter-copy article-body">

<p class="tagline">Le système ici. Vos fichiers là.</p>

Vos photos et vos projets ne partagent jamais l’espace du système. Celui-ci vit dans un endroit en lecture seule, et vos fichiers dans un autre. Beonux contrôle ses propres fichiers à chaque lecture, et refuse ceux qui ont été modifiés. Les spécialistes parlent de système immuable, ou atomique.

Cela protège le système, pas vos documents. Gardez-en une sauvegarde. Pour les spécialistes : le système est une image EROFS dans `/usr`, contrôlée par dm-verity.

</div>
</section>

<section class="guide-row" id="processors">
<h2>Votre processeur</h2>
<div class="chapter-copy article-body">

<p class="tagline">Une seule version. Rien à choisir.</p>

Beonux existe en une seule version. Elle est faite pour les puces Intel Core à partir de 2013 et pour les AMD Ryzen. Les cartes NVIDIA ne sont pas encore prises en charge.

Elle utilise le noyau de CachyOS. Le noyau est le cœur du système : il partage le temps du processeur entre vos apps. Nous ne promettons aucun gain de vitesse, car nous n’avons pas publié de test.

</div>
</section>

<section class="guide-row" id="ssh">
<h2>SSH post-quantique</h2>
<div class="chapter-copy article-body">

<p class="tagline">Des clés plus solides pour travailler à distance.</p>

SSH permet de travailler sur un autre ordinateur à distance. Quand cet ordinateur le permet, Beonux choisit un échange de clés conçu pour résister aux futurs ordinateurs quantiques. Il protège vos connexions SSH sortantes, et rien d’autre.

Pour les spécialistes : la méthode est `mlkem768x25519-sha256`.

</div>
</section>

<section class="guide-row" id="rust">
<h2>Écrit en Rust</h2>
<div class="chapter-copy article-body">

<p class="tagline">Moins de risques d’erreur.</p>

Rust est un langage de programmation. Il évite beaucoup d’erreurs de mémoire, des fautes que les pirates exploitent souvent. Nous écrivons donc des parties clés de Beonux en Rust :

- Le gestionnaire de fenêtres
- L’installation et les mises à jour
- Paramètres système et Aperçu
- Lecteur audio et Lecteur vidéo

Des outils de base viennent d’autres projets Rust. `sudo-rs` gère les droits d’administrateur, `ntpd-rs` règle l’heure et uutils fournit les commandes courantes.

Tout n’est pas en Rust. Le noyau Linux, les panneaux et beaucoup d’apps utilisent d’autres langages.

</div>
</section>

<section class="guide-row" id="inspect">
<h2>Examinez votre machine</h2>
<div class="chapter-copy article-body">

<p class="tagline">Ne nous croyez pas sur parole.</p>

Deux commandes le montrent. Ouvrez un terminal dans Beonux. `findmnt /usr` montre que le système est en lecture seule. `ss -tulnp` liste tous les services à l’écoute.

La [liste des tests](https://github.com/beonux/beonux-core/blob/e42d34ae2e7c83e36478153ef6f44c7c6c7c746f/docs/RELEASE-CHECKS.md) dit ce que nous testons avant une sortie, et ce que chaque test doit montrer.

</div>
</section>
