---
name: "Beonux"
short_name: "BX"
author: "Beonux"
date: "2026-12-20"
updated: "2027-01-01"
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
title: "Vie privée sur le site Beonux"
description: "Ni compte, ni script de mesure. Voyez ce que le site Beonux garde sur votre appareil et ce qui en sort quand vous suivez un lien."
layout: "page"
nav_platform: ""
eyebrow: "Vie privée"
headline: "Vos recherches ne regardent que vous."
lead: "Ni compte, ni script de mesure. Voici le peu que ce site garde sur votre appareil. Et ce qui en sort quand vous suivez un lien."
tour_label: "Visite guidée"
en_path: "/privacy/"
fr_path: "/fr/privacy/"
chapter_anchor: "search"
chapter_cta: "Comprendre la recherche"
---

<section class="guide-row" id="search">
<h2>Recherche et thème</h2>
<div class="chapter-copy article-body">

<p class="tagline">Vos mots restent dans l’onglet.</p>

La recherche se fait dans votre navigateur. Il télécharge un index, puis cherche vos mots sans les envoyer ailleurs. Fermez l’onglet et ils disparaissent.

La page d’accueil demande à votre navigateur si vous avez un Mac ou un PC. Elle coche alors la bonne réponse. Cela aussi reste dans votre navigateur.

Nous retenons une seule chose : le thème choisi, gardé sur votre appareil sous `theme`. Choisissez le thème système pour l’effacer. Pour le bureau lui-même, lisez le [guide du système](/fr/platform/).

</div>


```mermaid
sequenceDiagram
    accTitle: Où se déroule la recherche
    autonumber
    %% you: ingress
    %% tab: security
    %% site: storage
    participant you as Vous
    participant tab as Cet onglet
    participant site as beonux.com
    you->>tab: Ouvrir
    activate tab
    tab->>site: Lire l’index
    site-->>tab: L’envoyer
    you->>tab: Taper un mot
    tab->>tab: Le chercher
    tab-->>you: Les pages
    deactivate tab
```

Figure 1. Où se déroule la recherche - vos mots restent dans cet onglet, et seul l’index vient du site.

**Légende :** bleu : vous; vert : l’onglet de votre navigateur; gris : notre site; trait plein : une demande; trait pointillé : une réponse.

**Termes et unités :** Index : la liste des mots et des pages où l’on cherche. Onglet : la page ouverte dans votre navigateur.

</section>

<section class="guide-row" id="requests">
<h2>Les liens ouverts</h2>
<div class="chapter-copy article-body">

<p class="tagline">C’est vous qui choisissez ce qui sort.</p>

Pour afficher une page, notre hébergeur reçoit une demande pour le texte, les polices et les images. Les images viennent de CloudCDN. Le formulaire envoie votre titre à GitHub, où vous le relisez avant publication.

</div>
</section>

<section class="guide-row" id="desktop">
<h2>Le bureau Beonux</h2>
<div class="chapter-copy article-body">

<p class="tagline">À quoi votre ordinateur se connecte.</p>

Cette page parle du site. Le bureau va aussi en ligne.

- **Heure :** il la demande à Cloudflare et à deux services publics, en Allemagne et en Suède.
- **Noms des sites :** votre box cherche leurs adresses. Pour une recherche chiffrée chez Cloudflare, activez « DNS privé » dans Paramètres système. Coupez-le pour la page de connexion du Wi-Fi d’un hôtel.
- **Mises à jour :** il les cherche sur GitHub peu après le démarrage, puis une fois par jour. Il n’installe rien sans votre accord. GitHub est aussi contacté quand vous cherchez une liste de composants plus récente.
- **Météo :** elle reste éteinte tant que vous ne l’activez pas. Elle vient alors d’Open-Meteo, pour la ville de votre fuseau horaire ou le lieu que vous choisissez. D’autres services trouvent votre lieu sur la carte.
- **Musique :** la carte du lecteur peut prendre les pochettes chez Apple Music, iTunes et YouTube.
- **Paroles :** elles restent éteintes tant que vous ne les activez pas dans les réglages. Le titre, l’artiste, l’album et la durée du morceau peuvent alors partir vers six services. Ce sont Better Lyrics, Unison, LyricsPlus, LRCLIB, KuGou et YouTube Music. Vous pouvez désactiver chacun d’eux.
- **Liste des apps :** une fois installé, Beonux prend la liste des apps sur Flathub à votre première session, environ 54 Mo. La boutique l’a donc déjà quand vous l’ouvrez.
- **Apps :** Bazaar les prend sur Flathub, avec leurs images. Il contacte aussi son propre site, usebazaar.org. Chaque app a ses propres connexions. Dès qu’une app est installée, Beonux demande une fois par jour à Flathub s’il existe une mise à jour.

Nous avons aussi enregistré deux versions d’essai, environ une heure chacune. Elles ont contacté les services d’heure, Open-Meteo et GitHub. La boutique ouverte, elles ont aussi contacté Flathub et usebazaar.org. Quand nous y avons regardé des apps, leurs images venaient du site imgproxy.flathub.org.

Ces essais ne montrent pas tout. Nous n’avons pas installé d’app, et des images peuvent venir d’ailleurs. Cette liste n’est peut-être pas encore complète.

</div>
</section>

<section class="guide-row" id="contact">
<h2>Vos questions</h2>
<div class="chapter-copy article-body">

<p class="tagline">Une question sur vos données ?</p>

Pour une question sur vos données, écrivez à [contact@beonux.com](mailto:contact@beonux.com). Retirez vos identifiants et vos fichiers privés de tout rapport public.

</div>
</section>
