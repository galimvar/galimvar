<a href="https://remy-lagarre.netlify.app"><img width="100%" src="assets/auberge.svg" alt="Rémy Lagarre, développeur web fullstack junior. React, Node.js, Express, PostgreSQL. Cherche une alternance dès janvier à Nantes." /></a>

<p align="center">
<a href="https://remy-lagarre.netlify.app"><img height="46" src="assets/btn-portfolio.svg" alt="Entrer dans le portfolio" /></a>
<a href="https://www.linkedin.com/in/remy-lagarre/"><img height="46" src="assets/btn-linkedin.svg" alt="LinkedIn" /></a>
<a href="https://remy-lagarre.netlify.app/cv/remy-lagarre-cv.pdf"><img height="46" src="assets/btn-cv.svg" alt="CV en PDF" /></a>
</p>

<br>

<p><img width="100%" src="assets/ch-origines.svg" alt="Les origines : profil" /></p>

Pendant plus de dix ans, j’ai accompagné des groupes de jeunes pour qu’ils donnent vie à leurs projets, puis j’ai conçu et animé des escape games pour des équipes en entreprise. J’ai toujours aimé construire des choses qui fonctionnent pour les autres. Aujourd’hui, je reviens au développement, ma première formation, à **Ada Tech School** (Nantes).

> ✦ **Ouvert aux opportunités**<br>
> **Alternance en contrat de professionnalisation**, pour un titre RNCP de niveau 6 ou 7<br>
> 4 jours en entreprise, 1 jour en formation (le vendredi)<br>
> **Disponible dès janvier** · Nantes et nord Loire-Atlantique, télétravail partiel ou total bienvenu

<br>

<p><img width="100%" src="assets/ch-pouvoirs.svg" alt="Les pouvoirs : compétences" /></p>

<img align="left" width="76" src="assets/galimvar-incantation.webp" alt="Galimvar" />

> **Galimvar** — *La tour du mage, mes pouvoirs ne viennent pas de nulle part.*

<br clear="left">

<p align="center">
<img width="420" src="assets/pv-front.svg" alt="Frontend : JavaScript, HTML/CSS, React, Tailwind CSS, DaisyUI" />
<img width="420" src="assets/pv-back.svg" alt="Backend : Node.js, Express, API REST, Java, Spring Boot" />
<img width="420" src="assets/pv-data.svg" alt="Base de données : SQL, PostgreSQL" />
<img width="420" src="assets/pv-outils.svg" alt="Outils et méthodes : Git et GitHub, Docker, Jest, Vitest, Linear, user stories, wireframes" />
</p>

**Et sans magie :** curiosité · travail d’équipe · autonomie · esprit d’analyse

<br>

<p><img width="100%" src="assets/ch-exploits.svg" alt="Les exploits : projets" /></p>

<img align="left" width="76" src="assets/galimvar-crane.webp" alt="Galimvar" />

> **Galimvar** — *Le panneau de la guilde, ses exploits. C’est ici qu’on entre dans le concret.*

<br clear="left">

### [Vi’Assist](https://github.com/galimvar/viassist) · quête à 4
Application web qui centralise l’agenda et les échanges entre aidants et intervenants autour d’une personne en perte d’autonomie.

<details>
<summary>📜 Lire le parchemin de quête</summary>
<br>

**Mon rôle :** j’ai conçu et développé l’authentification et la gestion des droits, de bout en bout :
- connexion par **JWT stocké en cookie `httpOnly`** (expiration après 2 h, déconnexion manuelle), mots de passe hachés avec **bcrypt** ;
- **middleware Express** de contrôle d’accès basé sur 5 rôles (admin, intervenant, bénéficiaire, proche, invité) ;
- **routes protégées côté React** (React Router) selon le rôle de l’utilisateur.

**Stack :** React · Tailwind / DaisyUI · Node.js · Express · PostgreSQL<br>
→ [Mes pull requests (24)](https://github.com/galimvar/viassist/pulls?q=is%3Apr+author%3Agalimvar)

</details>

### [La Remise](https://github.com/Ekkrog/Adaremise) · quête en binôme
Application de gestion pour les bénévoles d’une ressourcerie : suivi des objets, gestion des stocks et caisse avec remises.

<details>
<summary>📜 Lire le parchemin de quête</summary>
<br>

**Mon rôle :**
- **suivi des objets** : modification des objets et gestion de leurs statuts ;
- **partie vente** : gestion du panier client et **application des remises** ;
- écran d’accueil et parcours de connexion (interface).

**Stack :** React · CSS · Node.js · Express · PostgreSQL<br>
→ Mes PR : [vente (#27)](https://github.com/Ekkrog/Adaremise/pull/27) · [suppression d’articles du panier (#31)](https://github.com/Ekkrog/Adaremise/pull/31) · [suivi des objets et connexion (#35)](https://github.com/Ekkrog/Adaremise/pull/35)

</details>

### [AdaQuiz](https://github.com/galimvar/adaquiz) · quête en binôme · [▶ Démo](https://adaquiz-remy.netlify.app/)
Un quiz Harry Potter pour les vrais fans : certaines questions sont difficiles si on n’a pas lu les livres.

<details>
<summary>📜 Lire le parchemin de quête</summary>
<br>

**Mon rôle :** j’ai développé le cœur du jeu en JavaScript vanilla :
- chargement des questions depuis un fichier JSON avec **`fetch` + `async/await`** ;
- affichage et validation des réponses par **manipulation du DOM** : bouton coloré selon la réponse, puis **modale** de retour ;
- intégration **HTML/CSS responsive** (mobile et desktop) des écrans de questions.

**Stack :** HTML5 · CSS3 · JavaScript (sans framework)

</details>

### [AdaDataviz](https://github.com/galimvar/adataviz) · quête en solo · [▶ Démo](https://adataviz-remy.netlify.app/)
Tous les événements culturels de Loire-Atlantique, filtrables par date et par thématique.

<details>
<summary>📜 Lire le parchemin de quête</summary>
<br>

**Ce que j’ai construit :**
- récupération des événements depuis l’**API open data de [data.loire-atlantique.fr](https://data.loire-atlantique.fr)** avec `fetch` ;
- affichage dynamique des résultats par **manipulation du DOM** ;
- **filtres par date et par thématique**, combinables, appliqués côté client en JavaScript.

**Stack :** HTML5 · CSS3 · JavaScript (sans framework)<br>
*CSS réalisé avec l’aide d’un assistant IA, puis relu et adapté.*

</details>

### [Pokémon Battler](https://github.com/galimvar/pokemon_java) · quête en solo (TP) · *en cours*
Simulateur de combats Pokémon en console, pour pratiquer la programmation orientée objet en Java.

<details>
<summary>📜 Lire le parchemin de quête</summary>
<br>

**Ce que j’ai construit :**
- modélisation objet : **classe abstraite** `Pokemon` et **7 types** en sous-classes (Feu, Eau, Plante…) qui redéfinissent force, faiblesses et montée de niveau (**polymorphisme**) ;
- **interface** `Dresseur` et classe abstraite commune, déclinées en 3 rôles (Explorateur, Apprenti, Maître d’arène) avec équipe limitée, badges et défenses d’arène ;
- moteur de combat entre dresseurs, **exception personnalisée** (`EquipePleineException`) et validation des données ;
- vérifications automatisées écrites à la main pour chaque étape du TP.

**Prochaines étapes :** tests JUnit, `enum` pour les types, système d’attaques.<br>
**Stack :** Java 17 · Maven

</details>

<details>
<summary>🔮 Consulter l’oracle des contributions</summary>
<br>
<p align="center">
<img alt="Série de contributions GitHub" src="https://streak-stats.demolab.com?user=galimvar&locale=fr&background=17141F&border=E0B04A&stroke=3A3350&ring=E0B04A&fire=E0B04A&currStreakNum=F3E9D2&sideNums=F3E9D2&currStreakLabel=5CC8B5&sideLabels=5CC8B5&dates=B9AFC9" />
</p>
</details>

<br>

<p><img width="100%" src="assets/ch-suite.svg" alt="La suite de l’aventure ? Contact" /></p>

<img align="left" width="76" src="assets/galimvar-parle.webp" alt="Galimvar" />

> **Galimvar** — *La porte du village : la suite, avec vous ? Envoie un pigeon !*

<br clear="left">

Je cherche une guilde (une équipe) pour mes prochaines aventures.

<a href="https://remy-lagarre.netlify.app/#contact"><img width="100%" src="assets/porte.svg" alt="La porte du village à l’aube : la suite s’écrit avec vous." /></a>

<p align="center">
<a href="https://remy-lagarre.netlify.app/#contact"><img height="46" src="assets/btn-message.svg" alt="Envoyer un message" /></a>
<a href="https://www.linkedin.com/in/remy-lagarre/"><img height="46" src="assets/btn-linkedin.svg" alt="LinkedIn" /></a>
</p>

<p align="center"><sub>🎲 Une petite passion D20 · Trois objets secrets se cachent dans <a href="https://remy-lagarre.netlify.app">le portfolio</a>.</sub></p>
<p align="center"><img src="https://komarev.com/ghpvc/?username=galimvar&label=Voyageurs&color=7a5a12&style=flat-square" alt="Nombre de visites du profil" /></p>
