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
title: "Beonux 0.0.1 | Images USB et état des essais"
description: "Beonux 0.0.1 est un aperçu du code source. Suivez l’arrivée de la première image USB signée, trouvez votre version et vérifiez-la."
software: "true"
layout: "page"
nav_release: "true"
nav_platform: ""
eyebrow: "Version 0.0.1 (Prodigy)"
headline: "Le code est là. Le téléchargement, pas encore."
lead: "Beonux 0.0.1 est un aperçu du code source. Le premier téléchargement arrivera une fois signé et testé. D’ici là, faites la visite complète dans votre navigateur."
tour_label: "Visite guidée"
en_path: "/release/"
fr_path: "/fr/release/"
chapter_anchor: "media"
chapter_cta: "Consulter les profils"
---

<section class="guide-row" id="media">
<h2>Images USB</h2>
<div class="chapter-copy article-body">

<p class="tagline">D’abord la signature. Ensuite la clé.</p>

Nous ne vous demanderons pas d’installer ce dont nous ne sommes pas sûrs. La première image sortira une fois signée et testée. [Découvrez le bureau dès maintenant](/fr/tour/), sans téléchargement.

Choisissez x86-64-v3 pour un PC Intel ou AMD compatible. Choisissez znver4 pour AMD Zen 4 ou Zen 5. [Vérifier mon matériel](/fr/live-usb/#hardware).

</div>
</section>

<section class="guide-row" id="notify">
<h2>Me prévenir quand c’est prêt</h2>
<div class="chapter-copy article-body">

<p class="tagline">Vous le saurez. Sans vous présenter.</p>

Il y a deux façons d’apprendre la sortie de la première image. Aucune ne nous donne votre adresse e-mail.

- **Dans un lecteur de flux :** ajoutez le [flux des versions](https://github.com/beonux/beonux-iso/releases.atom).
- **Sur GitHub :** connectez-vous, ouvrez la [page des versions](https://github.com/beonux/beonux-iso/releases), puis choisissez Watch, Custom et Releases. GitHub vous préviendra.

</div>
</section>

<section class="guide-row" id="verify">
<h2>Vérifier une image</h2>
<div class="chapter-copy article-body">

<p class="tagline">Assurez-vous qu’elle vient de nous.</p>

Une signature prouve que personne n’a modifié le fichier en route. Gardez ensemble l’ISO, son fichier .sha256 et son fichier .sig. Confirmez l’empreinte de notre clé ailleurs que sur la page de téléchargement.

Sur Linux, ouvrez le [dépôt ISO](https://github.com/beonux/beonux-iso/tree/d101b9e877a793cf053efbadc510e531155a547d). Donnez à ISO le chemin du fichier et à KEY celui de la clé authentifiée.

```sh
bash scripts/verify-iso.sh "$ISO" --sig "$ISO.sig" --pubkey "$KEY"
```

Arrêtez-vous si la signature ou la somme échoue. [Préparer la clé USB](/fr/live-usb/#usb).

</div>


```mermaid
flowchart TB
    accTitle: De l’image à la clé USB
    download["<b>Obtenir l’ISO</b><br/>Gardez les .sha256 et .sig"]:::ingress
    shield["<b>Vérifier la signature</b><br/>En cas d’échec, arrêtez"]:::security
    usb["<b>Écrire sur la clé</b><br/>Cette étape efface la clé"]:::control
    download --> shield --> usb
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
```

Figure 1. De l’image à la clé USB - vérifiez la signature avant d’écrire sur la clé, et arrêtez-vous si elle échoue.

**Légende :** bleu : ce que vous téléchargez; vert : un contrôle; ambre : une étape qui modifie la clé; trait plein : l’ordre.

**Termes et unités :** ISO : un fichier qui contient tout un système. SHA-256 : une empreinte du fichier. .sig : le fichier de notre signature. USB : la clé qui démarre votre ordinateur.

</section>

<section class="guide-row" id="evidence">
<h2>Ce qui a été testé</h2>
<div class="chapter-copy article-body">

<p class="tagline">Ce que nous savons. Ce qui reste à voir.</p>

Le bureau fonctionne. Chaque [capture du site](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md) vient d’une session en marche, en 5K. Le portable autour est une illustration.

Nous n’avons pas encore publié de résultats sur de vrais ordinateurs. Le retour automatique après un échec reste à prouver. La [liste des tests](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) montre chaque point ouvert.

</div>
</section>
