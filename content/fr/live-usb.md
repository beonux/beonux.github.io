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
title: "Essayer Beonux Linux sur clé USB, sur PC ou Mac Intel"
description: "Essayez le bureau Linux Beonux depuis une clé USB. Votre système reste sur son disque. Voyez ce qu’il faut, quoi vérifier et par où commencer."
layout: "page"
nav_pricing: "true"
eyebrow: "Premier démarrage"
headline: "Essayez Beonux avant de l’installer."
lead: "Utilisez tout le bureau depuis une clé USB. Votre système habituel reste sur son disque. S’il vous convient, installez-le plus tard. Sinon, éteignez et retirez la clé."
tour_label: "Visite guidée"
en_path: "/live-usb/"
fr_path: "/fr/live-usb/"
chapter_anchor: "hardware"
chapter_cta: "Vérifier votre matériel"
---

<nav class="chapter-nav" aria-label="Sur cette page"><a href="#test">Par où commencer</a><a href="#hardware">Configuration requise</a><a href="#works">Imprimante, son et Wi-Fi</a><a href="#usb">La clé USB</a><a href="#desktop">Démarrer sur la clé USB</a><a href="#install">Installer</a><a href="#return">Revenir</a></nav>

<section class="guide-row" id="test">
<h2>Par où commencer</h2>
<div class="chapter-copy article-body">

<p class="tagline">Donnez-lui un après-midi.</p>

Commencez par la [visite du bureau](/fr/tour/). Elle s’ouvre dans votre navigateur et prend quelques minutes.

Cela vous plaît ? Il vous faut une clé USB de rechange, une copie des fichiers qui comptent et un après-midi libre.

</div>
</section>

<section class="guide-row comparison" id="hardware">
<h2>Configuration requise</h2>
<div class="chapter-copy article-body">

<p class="tagline">Votre ordinateur est-il prêt ?</p>

<table>
<caption>Ce qu’il faut à votre ordinateur</caption>
<thead><tr><th scope="col">Élément</th><th scope="col">Il vous faut</th></tr></thead>
<tbody>
<tr><th scope="row">Processeur</th><td>Intel Core de 2013 ou plus récent, ou AMD Ryzen.</td></tr>
<tr><th scope="row">Carte graphique</th><td>Intel ou AMD. Les cartes NVIDIA ne sont pas encore prises en charge.</td></tr>
<tr><th scope="row">Mémoire</th><td>8 Go conseillés. Nous testons avec 4 Go, dans une machine virtuelle.</td></tr>
<tr><th scope="row">Démarrage</th><td>UEFI, présent sur presque tous les PC depuis 2013.</td></tr>
<tr><th scope="row">Clé USB</th><td>16 Go ou plus</td></tr>
<tr><th scope="row">Disque, pour installer</th><td>Au moins 30 Go, sur un disque que vous pouvez effacer</td></tr>
<tr><th scope="row"><a href="/fr/intel-mac/">Mac Intel</a></th><td>Devrait marcher sur la plupart des modèles de fin 2013 à 2020. Nous n’en avons encore essayé aucun.</td></tr>
<tr><th scope="row">Mac à puce Apple</th><td>Pas de version aujourd’hui : les puces Apple sont un autre type de processeur</td></tr>
</tbody>
</table>

Sous Windows, ouvrez Paramètres, Système, puis Informations système pour lire le nom du processeur. Sur Mac, ouvrez le menu Apple, puis À propos de ce Mac.

</div>
</section>

<section class="guide-row comparison" id="works">
<h2>Imprimante, webcam, son et Wi-Fi</h2>
<div class="chapter-copy article-body">

<p class="tagline">Branchez vos appareils et essayez-les.</p>

<table>
<caption>Ce que Beonux prend en charge</caption>
<thead><tr><th scope="col">Appareil</th><th scope="col">À quoi s’attendre</th></tr></thead>
<tbody>
<tr><th scope="row">Imprimante</th><td>Les imprimantes récentes marchent en USB ou par le réseau, sans pilote à installer.</td></tr>
<tr><th scope="row">Wi-Fi et Bluetooth</th><td>Inclus pour les marques les plus courantes. Un Mac à puce T2 a besoin de <a href="/fr/intel-mac/#t2">fichiers de son propre macOS</a>.</td></tr>
<tr><th scope="row">Son et micro</th><td>Inclus pour les portables, les PC de bureau et les Mac Intel</td></tr>
<tr><th scope="row">Webcam</th><td>La plupart des caméras USB et de portable</td></tr>
<tr><th scope="row">Veille</th><td>L’écran se verrouille avant la mise en veille.</td></tr>
<tr><th scope="row">Chiffrement du disque</th><td>L’installateur chiffre toujours le disque. Vous choisissez la phrase secrète.</td></tr>
</tbody>
</table>

Linux ne peut pas promettre chaque appareil. C’est pourquoi la clé USB vient d’abord : essayez votre imprimante, votre caméra et votre casque avant d’installer.

</div>
</section>

<section class="guide-row" id="usb">
<h2>La clé USB</h2>
<div class="chapter-copy article-body">

<p class="tagline">Trois étapes, et elle est prête.</p>

Le téléchargement est le système entier, dans un seul fichier. Un outil le copie sur une clé, et votre ordinateur peut démarrer dessus. Cette opération efface toute la clé.

1. <a class="page-link" href="/fr/release/#media">Téléchargez Beonux</a>
2. [Vérifiez le fichier](/fr/release/#verify) pour savoir qu’il est entier et qu’il vient de nous.
3. Débranchez vos autres disques. Dans Fedora Media Writer, choisissez le fichier, puis votre clé d’après sa taille.

<p class="page-links"><a href="/fr/release/#notify">Suivre les nouvelles versions</a></p>

</div>
</section>

<section class="guide-row" id="desktop">
<h2>Démarrer sur la clé USB</h2>
<div class="chapter-copy article-body">

<p class="tagline">Rien n’est installé. Explorez.</p>

Sur un PC avec Windows, retrouvez votre [clé de récupération BitLocker](https://support.microsoft.com/fr-fr/windows/find-your-bitlocker-recovery-key-6b71ad27-0b89-ea08-f143-056f5ab347d6) avant l’étape 1. Gardez-la ailleurs, car Windows peut la demander.

1. **Sur un PC, ajoutez une fois la clé de Beonux.** Sans elle, Secure Boot refuse la clé USB. Notre manuel montre [chaque étape](https://github.com/beonux/beonux-wiki/blob/74c3f2b4c7687b6913dfe005b57294f04f155759/content/fr/installation.md#ajoutez-la-clé-de-beonux-une-seule-fois).
2. **Choisissez la clé USB à l’allumage.** Appuyez aussitôt sur F12, F11, F9 ou Échap, selon la marque. Sur un Mac Intel, maintenez Option.
3. **Tapez le mot de passe `beonux`.** Choisissez-en ensuite un nouveau, deux fois. Il ne sert que pour la clé USB.

Beonux démarre en anglais, avec un clavier américain. Dans ce premier mot de passe, évitez donc A, Q, Z, W, M et les chiffres.

Pour passer au français, ouvrez System Settings. Choisissez Layout sous Keyboard, et Language sous General. La langue change à la prochaine connexion.

Ouvrez maintenant une app, lancez un morceau, baissez la lumière. Ce que vous enregistrez sur la clé USB n’est pas chiffré : n’y laissez rien de privé.

</div>


```mermaid
flowchart TB
    accTitle: La première session live
    power["<b>Démarrer sur la clé</b><br/>Dans le menu de démarrage"]:::ingress
    desktop["<b>Essayer le bureau</b><br/>Une app, un morceau"]:::control
    note["<b>Noter ce qui manque</b><br/>Son, Wi-Fi, lumière et veille"]:::storage
    power --> desktop --> note
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. Le premier démarrage - démarrez sur la clé, essayez le bureau et notez ce qui manque.

**Légende :** bleu : le point de départ; ambre : ce que vous faites; gris : ce que vous gardez; trait plein : l’ordre.

**Termes et unités :** USB : la clé qui démarre votre ordinateur. Wi-Fi : votre réseau sans fil.

</section>

<section class="guide-row" id="desktop-pc">
<h2>Essayer vos écrans et le son</h2>
<div class="chapter-copy article-body">

<p class="tagline">Avec vos appareils de tous les jours.</p>

Branchez les écrans, les enceintes et le réseau de tous les jours. Faites glisser une fenêtre d’un écran à l’autre. Le texte est-il net ? Le son sort-il au bon endroit ?

Sur un portable, débranchez le chargeur. Fermez le capot, prenez un café, rouvrez. Le Wi-Fi devrait vous attendre.

</div>
</section>

<section class="guide-row" id="install">
<h2>Installer Beonux</h2>
<div class="chapter-copy article-body">

<p class="tagline">Cela efface tout un disque. Sauvegardez d’abord.</p>

L’installateur prend tout un disque et efface son contenu. Il ne peut pas le partager avec Windows ou macOS. Utilisez un disque de rechange ou un second ordinateur.

1. Copiez vos fichiers sur un autre disque, et ouvrez-en un pour vérifier la copie.
2. Démarrez sur la clé USB et choisissez **Installer Beonux** dans la fenêtre d’accueil.
3. Relisez deux fois le nom et la taille du disque avant de confirmer.
4. Notez la clé de récupération sur papier, avec ses tirets. Elle ouvre le disque si vous oubliez la phrase secrète.

À la fin, retirez la clé USB et redémarrez. Tapez la phrase secrète, puis encore le mot de passe `beonux`, et choisissez le vôtre. Notre manuel montre [chaque étape](https://github.com/beonux/beonux-wiki/blob/74c3f2b4c7687b6913dfe005b57294f04f155759/content/fr/installation.md#lancer-linstallateur).

<p class="page-links"><a href="/fr/platform/#update">Voir comment se passent les mises à jour</a> <a href="/fr/contact/">Transmettre un résultat</a></p>

</div>
</section>

<section class="guide-row" id="return">
<h2>Revenir à Windows ou à macOS</h2>
<div class="chapter-copy article-body">

<p class="tagline">Partez quand vous voulez. Voici comment.</p>

<h3>Après un essai sur clé USB</h3>

Éteignez, retirez la clé USB et rallumez. Windows ou macOS s’ouvre comme avant. La clé de Beonux peut rester, ou vous pouvez [la retirer](https://github.com/beonux/beonux-wiki/blob/74c3f2b4c7687b6913dfe005b57294f04f155759/content/fr/installation.md#ajoutez-la-clé-de-beonux-une-seule-fois).

<h3>Après une installation sur un disque de rechange</h3>

Choisissez votre ancien disque dans le menu de démarrage. Votre système y est toujours.

<h3>Après une installation à la place de l’ancien système</h3>

Ce système est effacé : il faut le réinstaller. Copiez d’abord vos fichiers de Beonux vers un autre disque. Pour Windows, créez une clé USB avec l’[outil de Microsoft](https://support.microsoft.com/fr-fr/windows/create-installation-media-for-windows-99a58364-8c02-206f-aa6f-40c3b507420d) sur un autre PC. Pour un Mac, démarrez la [Récupération macOS](https://support.apple.com/fr-fr/102655) et choisissez de réinstaller macOS.

Ce n’est pas la même chose qu’annuler une mise à jour de Beonux. Pour cela, voyez [comment revenir en arrière](/fr/platform/#update).

</div>
</section>

