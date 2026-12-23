---
name: "Beonux"
short_name: "BX"
author: "Beonux"
date: "2026-12-20"
news_publication_date: "2026-12-20"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://beonux.com"
locale_path: "/fr/"
base_path: "/"
site_path: "/"
site_url: "https://beonux.com/"
en_current: ""
fr_current: " aria-current=\"true\""
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Porcelaine"
label_theme_dark: "Dusk"
ui_skip_link: "Aller au contenu"
ui_platform: "Cœur"
ui_solutions: "Bureau"
ui_pricing: "Essayer"
ui_press: "Presse"
ui_contact: "Contact"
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
ui_footer_note: "Licence MIT. Site officiel Beonux OS."
ui_explore_desktop: "Voir le bureau"
slug_platform: "platform"
slug_solutions: "solutions"
slug_pricing: "pricing"
slug_contact: "contact"
title: "Cœur & Architecture — Beonux OS"
description: "EROFS + dm-verity en lecture seule, Btrfs /home, noyau CachyOS et SSH post-quantique."
keywords: "architecture Beonux, EROFS dm-verity, A/B, CachyOS, Distrobox"
layout: "page"
nav_platform: "true"
eyebrow: "Cœur & Architecture"
headline: "Garder le cœur stable"
lead: "Beonux associe Arch Linux, le noyau CachyOS et des fichiers système verrouillés en lecture seule."
---

Choisissez `x86-64-v3` pour PC Intel et AMD, ou `znver4` pour AMD Zen 4 et 5. Les Mac Intel se testent par modèle, hors Apple Silicon.

## Que se passe-t-il quand vous sauvez un fichier ?

Vos fichiers vivent sur Btrfs dans votre dossier perso. Le système `/usr` reste dans une image EROFS fixe. Linux vérifie ses blocs avec `dm-verity` face à une empreinte sûre.

## Une seconde chance au boot

Le plan A/B laisse trois essais à une nouvelle version. Le contrôle santé vérifie les services avant validation. Les tests de panne forcée continuent, gardez donc une copie à part.

## Une vie privée durable

OpenSSH préfère `mlkem768x25519-sha256` face aux serveurs récents. Cet accord unit ML-KEM-768 et X25519 pour SSH seul. Les vieux hôtes gardent un repli sûr.

Le premier login tourne hors ligne sans appel web. Vérifiez `ss -tulnp` et notez que l'IA en option écoute juste sur loopback. Lisez le [Beonux Wiki](https://wiki.beonux.com/fr/architecture/).
