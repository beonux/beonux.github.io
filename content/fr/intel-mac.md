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
title: "Linux sur Mac Intel | iMac, Mac mini et MacBook"
description: "Votre Mac Intel peut-il faire tourner Beonux ? Cherchez le modèle et l’année, voyez s’il a une puce T2 et essayez Linux sur une clé USB."
layout: "page"
nav_pricing: ""
eyebrow: "Compatibilité Mac Intel"
headline: "Votre Mac Intel n’a pas dit son dernier mot."
lead: "Le dernier macOS d’Apple laisse les Mac Intel de côté. Leur écran et leur clavier ont peut-être encore de belles années. Trouvez votre modèle, puis essayez Beonux sur une clé USB."
tour_label: "Visite guidée"
en_path: "/intel-mac/"
fr_path: "/fr/intel-mac/"
chapter_anchor: "identify"
chapter_cta: "Identifier mon Mac"
nav_mac: "true"
---

<section class="guide-row comparison" id="identify">
<h2>Intel ou puce Apple</h2>
<div class="chapter-copy article-body">

<p class="tagline">Deux clics pour savoir.</p>

Beonux devrait marcher sur les Mac de ce tableau, mais nous n’en avons encore essayé aucun. Démarrez depuis une clé USB, et laissez macOS à sa place.

Dans le menu Apple, choisissez À propos de ce Mac. Avec un processeur Intel, continuez. Avec une puce M, faites plutôt la [visite dans votre navigateur](/fr/tour/).

Cherchez ensuite le modèle et l’année. Si le vôtre est dans la dernière colonne, voyez [quel réglage changer](#t2). Certains modèles plus anciens ont une carte NVIDIA. Les cartes NVIDIA ne sont pas encore prises en charge.

<table>
<caption>Les Mac Intel par modèle et par année</caption>
<thead><tr><th scope="col">Mac</th><th scope="col">Tel quel</th><th scope="col">Un réglage</th></tr></thead>
<tbody>
<tr><th scope="row">MacBook Air</th><td>De 2013 à 2017</td><td>De 2018 à 2020</td></tr>
<tr><th scope="row">MacBook Pro</th><td>De fin 2013 à 2017</td><td>De 2018 à 2020</td></tr>
<tr><th scope="row">MacBook 12"</th><td>De 2015 à 2017</td><td>Aucun</td></tr>
<tr><th scope="row">iMac</th><td>De fin 2013 à 2019</td><td>27 pouces de 2020, et iMac Pro</td></tr>
<tr><th scope="row">Mac mini</th><td>Fin 2014</td><td>2018</td></tr>
<tr><th scope="row">Mac Pro</th><td>Aucun : le processeur de 2013 est trop ancien</td><td>2019</td></tr>
</tbody>
</table>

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

<p class="tagline">Un réglage à changer, et comment le remettre.</p>

Beaucoup de Mac de 2018 à 2020 ont une puce Apple T2. C’est elle qui autorise le démarrage. Dans Informations système, cherchez-la sous Contrôleur ou iBridge, ou consultez la [liste des Mac T2 d’Apple](https://support.apple.com/fr-fr/103265).

Beonux contient les pilotes qu’il faut à ces Mac pour le clavier, le pavé tactile et le son. Le Wi-Fi demande aussi des fichiers qui appartiennent à Apple, et nous n’avons pas le droit de les fournir. Un [petit script](https://github.com/beonux/beonux-core/blob/main/docs/MAC.md) les copie depuis votre propre macOS : lancez-le avant de l’effacer.

Tout ne marche pas aussi bien ici, d’après le [projet t2linux](https://wiki.t2linux.org/state/), qui crée ces pilotes. Le micro intégré est faible, et la veille pose problème sur certains modèles. Sur d’autres, le Bluetooth grésille avec un Wi-Fi en 2,4 GHz : choisissez un réseau en 5 GHz.

Pour le démarrer, redémarrez le Mac et maintenez ⌘ + R. Dans l’[utilitaire Sécurité au démarrage](https://support.apple.com/fr-fr/102522), choisissez Aucune sécurité et autorisez les supports externes. Votre Mac ne vérifie alors plus ce qui démarre, macOS compris. Une personne qui a votre Mac en main pourrait y démarrer un autre système.

Pour revenir en arrière, ouvrez la même fenêtre, choisissez Sécurité maximale et interdisez les supports externes. macOS démarre comme avant, et Beonux ne démarre plus.

</div>
</section>

<section class="guide-row" id="desktop-mac">
<h2>iMac et Mac mini</h2>
<div class="chapter-copy article-body">

<p class="tagline">Commencez par l’écran.</p>

Sur iMac, commencez par l’écran : est-il net, et la luminosité répond-elle ? Sur Mac mini, branchez l’écran et les enceintes de tous les jours.

Mettez-le en veille, puis réveillez-le. Notez l’année, le processeur et ce qui a marché.

</div>
</section>

<section class="guide-row" id="test">
<h2>Avant l’installation</h2>
<div class="chapter-copy article-body">

<p class="tagline">Essayez une journée ordinaire avant de décider.</p>

Démarrer, c’est le plus facile. Écrivez un message, lancez une visio et regardez une vidéo au casque. Fermez le capot entre deux tâches.

Prenez une clé USB de rechange et laissez macOS sur son disque. S’il manque quelque chose, notez le modèle et [dites-le-nous](/fr/contact/).

<p class="page-links"><a href="/fr/live-usb/">Préparer la clé USB</a> <a href="/fr/live-usb/#return">Revenir à macOS</a></p>

</div>
</section>
