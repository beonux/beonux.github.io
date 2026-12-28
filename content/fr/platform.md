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
title: "Sécurité de Beonux Linux | Mises à jour et récupération"
description: "Découvrez comment Beonux protège les fichiers du système, prépare chaque mise à jour dans une seconde copie et garde vos documents à part."
layout: "page"
nav_platform: "true"
eyebrow: "Architecture système"
headline: "Solide en dessous. Libre au-dessus."
lead: "Le meilleur système est celui qu’on oublie. Beonux garde ses fichiers en lecture seule et prépare les mises à jour dans une seconde copie. Vos documents ont leur propre espace."
tour_label: "Visite guidée"
en_path: "/platform/"
fr_path: "/fr/platform/"
chapter_anchor: "processors"
chapter_cta: "Examiner le système"
---

<nav class="chapter-nav" aria-label="Sur cette page"><a href="#processors">Profils de processeur</a><a href="#storage">Stockage</a><a href="#update">Mises à jour du système</a><a href="#ssh">SSH post-quantique</a><a href="#inspect">Examinez votre machine</a></nav>

<section class="guide-row" id="daily">
<h2>Système en lecture seule</h2>
<div class="chapter-copy article-body">

<p class="tagline">Le système tient bon. À vous de bouger.</p>

Installez, supprimez, essayez. Une appli ordinaire ne peut pas réécrire les fichiers protégés du système. Vos outils changent, les fondations restent.

Elle peut toujours modifier les documents de votre compte. Gardez une copie de tout ce qui compte.

</div>
</section>

<section class="guide-row" id="processors">
<h2>Profils de processeur</h2>
<div class="chapter-copy article-body">

<p class="tagline">Deux versions. Une pour vous.</p>

Beonux utilise le noyau CachyOS et existe en deux versions. La version x86-64-v3 vise les processeurs Intel et AMD compatibles. La version znver4 vise AMD Zen 4 et Zen 5.

Nous n’avons pas encore publié de mesures de vitesse. Le jour venu, elles nommeront la machine et le test.

</div>
</section>

<section class="guide-row" id="storage">
<h2>Stockage</h2>
<div class="chapter-copy article-body">

<p class="tagline">Le système ici. Votre vie là.</p>

Vos photos et vos projets ne partagent jamais l’espace du système. Celui-ci vit dans `/usr`, une image scellée en lecture seule. Vos fichiers vivent sur un stockage ordinaire.

À chaque lecture, le noyau compare les blocs du système à une empreinte de confiance. C’est le rôle de dm-verity, sur une image EROFS. Vos propres fichiers, eux, ont toujours besoin d’une sauvegarde.

</div>
</section>

<section class="guide-row" id="update">
<h2>Mises à jour du système</h2>
<div class="chapter-copy article-body">

<p class="tagline">Essayez le neuf. Gardez le connu.</p>

La mise à jour s’installe à côté de la version que vous utilisez. Démarrez-la une fois. Si elle vous convient, gardez-la. Sinon, le redémarrage suivant est conçu pour vous ramener où vous étiez.

Une nouvelle version a trois essais pour démarrer, avec un contrôle de base. Ce contrôle n’entend pas votre micro et ne voit pas votre écran. Ouvrez un vrai fichier et passez un appel avant de décider.

Lancez `beonux-upgrade status` pour voir les deux copies. Les [notes de mise à jour](https://github.com/beonux/beonux-upgrade/tree/6f2834fa15968d03453a8510fa2198b3fdb60911#configuration) précisent ce qui reste à vérifier.

Le retour automatique n’a pas encore fait ses preuves sur du vrai matériel. Pour l’essayer, prenez une machine virtuelle et gardez une copie de votre fichier à l’extérieur.

</div>


```mermaid
stateDiagram-v2
    accTitle: Une mise à jour à l’essai
    state "<b>Nouvelle version</b><br/>À côté de l’actuelle" as spare
    state "<b>Démarrage d’essai</b><br/>Trois essais au plus" as trial
    state "<b>Elle reste</b><br/>Pour vos démarrages" as kept
    state "<b>Version connue</b><br/>Celle d’avant l’essai" as back
    state check <<choice>>
    [*] --> spare
    spare --> trial: Vous redémarrez
    trial --> check: Contrôle de base
    check --> kept: Vous la gardez
    check --> back: Sinon
    kept --> [*]
    back --> [*]
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
    class spare control
    class trial control
    class kept security
    class back storage
```

Figure 1. Une mise à jour à l’essai - la nouvelle version attend à côté de l’ancienne, et vous décidez ensuite.

**Légende :** ambre : une version à l’essai; vert : le contrôle, et la version gardée; gris : la version d’avant; trait plein : la suite.

**Termes et unités :** Version : une copie complète du système. Contrôle de base : un test simple du démarrage.

</section>

<section class="guide-row" id="ssh">
<h2>SSH post-quantique</h2>
<div class="chapter-copy article-body">

<p class="tagline">Prêt pour les ordinateurs de demain.</p>

Certaines données doivent rester secrètes longtemps. Avec un serveur SSH compatible, Beonux préfère `mlkem768x25519-sha256`. Ce mode associe un échange de clés éprouvé à un autre, conçu pour résister aux attaques quantiques.

Les deux ordinateurs doivent le prendre en charge. Il protège vos connexions SSH sortantes, et rien d’autre.

</div>
</section>

<section class="guide-row" id="inspect">
<h2>Examinez votre machine</h2>
<div class="chapter-copy article-body">

<p class="tagline">Ne nous croyez pas sur parole.</p>

Ouvrez un terminal et interrogez le système. `findmnt /usr` montre qu’il est en lecture seule. `ss -tulnp` liste tous les services à l’écoute.

La [liste des tests](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) montre ce qui est vérifié et ce qui reste ouvert.

</div>
</section>
