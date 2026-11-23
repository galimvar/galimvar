<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=gradient&height=160&section=header&text=R%C3%A9my%20L&fontSize=42&fontAlignY=35" />

# Rémy L ✨

Développeur Fullstack junior en formation à Ada Tech School (Nantes), je recherche une alternance en contrat de
professionnalisation (4 jours en entreprise, 1 jour en cours) pour préparer un titre RNCP niveau 6. Après plus de
dix ans dans l'animation et la formation, je me reconvertis dans le développement : BTS Informatique de gestion,
applications React, Node.js, Express et PostgreSQL.

## 🧰 Compétences
<table><tr>
<td valign="top">
<h3>🛠️ Techniques</h3>
<div>
<img alt="HTML5" src="https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white" />
<img alt="CSS3" src="https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white" />
<img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=white" />
<img alt="React" src="https://img.shields.io/badge/React-61DAFB?style=flat&logo=react&logoColor=white" />
<img alt="Node.js" src="https://img.shields.io/badge/Node.js-339933?style=flat&logo=nodedotjs&logoColor=white" />
<img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=flat&logo=git&logoColor=white" />
<img alt="Tailwind CSS" src="https://img.shields.io/badge/Tailwind%20CSS-38B2AC?style=flat&logo=tailwindcss&logoColor=white" />
<img alt="Express" src="https://img.shields.io/badge/Express-000000?style=flat&logo=express&logoColor=white" />
<img alt="Java" src="https://img.shields.io/badge/Java-007396?style=flat&logo=openjdk&logoColor=white" />
<img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white" />
<img alt="Docker" src="https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white" />
<img alt="GitHub" src="https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white" />
<img alt="Jest" src="https://img.shields.io/badge/Jest-C21325?style=flat&logo=jest&logoColor=white" />
<img alt="Vitest" src="https://img.shields.io/badge/Vitest-6E9F18?style=flat&logo=vitest&logoColor=white" />
<img alt="Linear" src="https://img.shields.io/badge/Linear-555555?style=flat&logo=linear&logoColor=white" />
</div>
</td>
<td valign="top">
<h3>🤝 Soft skills</h3>
<ul>
<li>Curiosité</li>
<li>Travail d’équipe</li>
<li>Autonomie</li>
<li>Esprit d’analyse</li>
</ul>
</td>
</tr></table>

## 📌 Projets

### [Vi’Assist](https://github.com/galimvar/viassist) · projet d’équipe (4 personnes)
Application web qui centralise l’agenda et les échanges entre aidants et intervenants autour d’une personne en perte d’autonomie.

**Mon rôle :** j’ai conçu et développé l’authentification et la gestion des droits, de bout en bout :
- connexion par **JWT stocké en cookie `httpOnly`** (expiration après 2 h, déconnexion manuelle), mots de passe hachés avec **bcrypt** ;
- **middleware Express** de contrôle d’accès basé sur 5 rôles (admin, intervenant, bénéficiaire, proche, invité) ;
- **routes protégées côté React** (React Router) selon le rôle de l’utilisateur.

**Stack :** React · Tailwind / DaisyUI · Node.js · Express · PostgreSQL
→ [Mes pull requests (18)](https://github.com/galimvar/viassist/pulls?q=is%3Apr+author%3Agalimvar)

### [La Remise](https://github.com/Ekkrog/Adaremise) · projet en binôme
Application de gestion pour les bénévoles d’une ressourcerie : suivi des objets, gestion des stocks et caisse avec remises.

**Mon rôle :**
- **suivi des objets** : modification des objets et gestion de leurs statuts ;
- **partie vente** : gestion du panier client et **application des remises** ;
- écran d’accueil et parcours de connexion (interface).

**Stack :** React · CSS · Node.js · Express · PostgreSQL
→ Mes PR : [vente (#27)](https://github.com/Ekkrog/Adaremise/pull/27) · [suppression d’articles du panier (#31)](https://github.com/Ekkrog/Adaremise/pull/31) · [suivi des objets et connexion (#35)](https://github.com/Ekkrog/Adaremise/pull/35)

### [AdaQuiz](https://github.com/galimvar/adaquiz) · projet en binôme · [▶ Démo](https://adaquiz-remy.netlify.app/)
Un quiz Harry Potter pour les vrais fans : certaines questions sont difficiles si on n’a pas lu les livres.

**Mon rôle :** j’ai développé le cœur du jeu en JavaScript vanilla :
- chargement des questions depuis un fichier JSON avec **`fetch` + `async/await`** ;
- affichage et validation des réponses par **manipulation du DOM** : bouton coloré selon la réponse, puis **modale** de retour ;
- intégration **HTML/CSS responsive** (mobile et desktop) des écrans de questions.

**Stack :** HTML5 · CSS3 · JavaScript (sans framework)

### [AdaDataviz](https://github.com/galimvar/adataviz) · projet solo · [▶ Démo](https://adataviz-remy.netlify.app/)
Tous les événements culturels de Loire-Atlantique, filtrables par date et par thématique.

**Ce que j’ai construit :**
- récupération des événements depuis l’**API open data de [data.loire-atlantique.fr](https://data.loire-atlantique.fr)** avec `fetch` ;
- affichage dynamique des résultats par **manipulation du DOM** ;
- **filtres par date et par thématique**, combinables, appliqués côté client en JavaScript.

**Stack :** HTML5 · CSS3 · JavaScript (sans framework)
*CSS réalisé avec l’aide d’un assistant IA, puis relu et adapté.*

### [Pokémon Battler](https://github.com/galimvar/pokemon_java) · projet solo (TP) · *en cours*
Simulateur de combats Pokémon en console, pour pratiquer la programmation orientée objet en Java.

**Ce que j’ai construit :**
- modélisation objet : **classe abstraite** `Pokemon` et **7 types** en sous-classes (Feu, Eau, Plante…) qui redéfinissent force, faiblesses et montée de niveau (**polymorphisme**) ;
- **interface** `Dresseur` et classe abstraite commune, déclinées en 3 rôles (Explorateur, Apprenti, Maître d’arène) avec équipe limitée, badges et défenses d’arène ;
- moteur de combat entre dresseurs, **exception personnalisée** (`EquipePleineException`) et validation des données ;
- vérifications automatisées écrites à la main pour chaque étape du TP.

**Prochaines étapes :** tests JUnit, `enum` pour les types, système d’attaques.
**Stack :** Java 17 · Maven


## 📊 Statistiques GitHub


<table><tr>
<td valign="top">
<h3>🔥 Série de contributions</h3>
<img alt="Série de contributions" src="https://streak-stats.demolab.com?user=galimvar&theme=radical&hide_border=true" />
</td>
</tr></table>

### 📈 Contributions
![Calendrier des contributions GitHub](https://ghchart.rshah.org/fe428e/galimvar)

## 🗂️ Résumé du profil
<p><img width="100%" alt="Activité du profil GitHub" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=galimvar&theme=radical" /></p>
<p>
<img width="32%" alt="Langages les plus commités" src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=galimvar&theme=radical" />
<img width="32%" alt="Dépôts par langage" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=galimvar&theme=radical" />
</p>

## 🔗 Liens
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/galimvar)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/remy-lagarre/)

## 🎉 Fun
- 🎯 Fun fact : Une petite passion D20.

![Visites du profil](https://komarev.com/ghpvc/?username=galimvar&label=Visites&color=0369a1&style=flat)

<!-- readme-generator:config eyJuYW1lIjoiUsOpbXkgTCIsInVzZXJuYW1lIjoiZ2FsaW12YXIiLCJiaW8iOiJEw6l2ZWxvcHBldXIgRnVsbHN0YWNrIGp1bmlvciBlbiBmb3JtYXRpb24gw6AgQWRhIFRlY2ggU2Nob29sIChOYW50ZXMpLCBqZSByZWNoZXJjaGUgdW5lIGFsdGVybmFuY2UgZW4gY29udHJhdCBkZVxucHJvZmVzc2lvbm5hbGlzYXRpb24gKDQgam91cnMgZW4gZW50cmVwcmlzZSwgMSBqb3VyIGVuIGNvdXJzKSBwb3VyIHByw6lwYXJlciB1biB0aXRyZSBSTkNQIG5pdmVhdSA2LiBBcHLDqHMgcGx1cyBkZVxuZGl4IGFucyBkYW5zIGwnYW5pbWF0aW9uIGV0IGxhIGZvcm1hdGlvbiwgamUgbWUgcmVjb252ZXJ0aXMgZGFucyBsZSBkw6l2ZWxvcHBlbWVudCA6IEJUUyBJbmZvcm1hdGlxdWUgZGUgZ2VzdGlvbixcbmFwcGxpY2F0aW9ucyBSZWFjdCwgTm9kZS5qcywgRXhwcmVzcyBldCBQb3N0Z3JlU1FMLiIsInNvZnRTa2lsbHNQcmVzZXQiOlsiQ3VyaW9zaXTDqSIsIlRyYXZhaWwgZOKAmcOpcXVpcGUiLCJBdXRvbm9taWUiLCJFc3ByaXQgZOKAmWFuYWx5c2UiXSwic29mdFNraWxsc0N1c3RvbSI6IiIsImtleVNraWxscyI6W3sibmFtZSI6IiIsInJlcG8iOiIiLCJsaW5rIjoiIn0seyJuYW1lIjoiIiwicmVwbyI6IiIsImxpbmsiOiIifSx7Im5hbWUiOiIiLCJyZXBvIjoiIiwibGluayI6IiJ9XSwicGlubmVkUmVwb3MiOiJWaSdBc3Npc3QsIExhIFJlbWlzZSwgUG9rw6ltb25fSmF2YSIsImxpbmtzIjp7ImdpdGh1YiI6Imh0dHBzOi8vZ2l0aHViLmNvbS9nYWxpbXZhciIsImxpbmtlZGluIjoiaHR0cHM6Ly93d3cubGlua2VkaW4uY29tL2luL3JlbXktbGFnYXJyZS8iLCJ3ZWJzaXRlIjoiIn0sImJhZGdlc1ByZXNldCI6WyJIVE1MNSIsIkNTUzMiLCJKYXZhU2NyaXB0IiwiUmVhY3QiLCJOb2RlSlMiLCJHaXQiLCJUYWlsd2luZCIsIkV4cHJlc3MiLCJKYXZhIiwiUG9zdGdyZVNRTCIsIkRvY2tlciIsIkdpdEh1YiIsIkplc3QiLCJWaXRlc3QiXSwiYmFkZ2VzQ3VzdG9tIjoiTGluZWFyIiwic2tpbGxzRGlzcGxheSI6ImJhZGdlcyIsInR5cGluZ0xpbmVzIjoiQmllbnZlbnVlIHN1ciBtb24gcHJvZmlsIPCfkYtcbkrigJlhaW1lIGFwcHJlbmRyZSBldCBwYXJ0YWdlciIsInN1bW1hcnlDYXJkcyI6WyJwcm9maWxlLWRldGFpbHMiLCJtb3N0LWNvbW1pdC1sYW5ndWFnZSIsInJlcG9zLXBlci1sYW5ndWFnZSJdLCJ0cm9waHlCYXNlVXJsIjoiaHR0cHM6Ly90cm9waHkucnlnbGNsb3VkLm5ldCIsInN0eWxlIjoiZW1vamkiLCJzdGF0c1RoZW1lIjoicmFkaWNhbCIsInN0YXRzQmFzZVVybCI6Imh0dHBzOi8vZ2l0aHViLXJlYWRtZS1zdGF0cy52ZXJjZWwuYXBwIiwic2VjdGlvbnMiOnsiaGVhZGVyIjp0cnVlLCJ0eXBpbmciOmZhbHNlLCJiaW8iOnRydWUsImJhZGdlcyI6dHJ1ZSwic29mdFNraWxscyI6dHJ1ZSwia2V5U2tpbGxzIjpmYWxzZSwicHJvamVjdHMiOnRydWUsInN0YXRzIjp0cnVlLCJzdW1tYXJ5Q2FyZHMiOnRydWUsInRyb3BoaWVzIjpmYWxzZSwibGlua3MiOnRydWUsImZ1biI6dHJ1ZSwiY2hhbmdlbG9nIjpmYWxzZSwidmlzaXRvcnMiOnRydWV9LCJzZWN0aW9uT3JkZXIiOlsiaGVhZGVyIiwidHlwaW5nIiwiYmlvIiwiYmFkZ2VzIiwic29mdFNraWxscyIsImtleVNraWxscyIsInByb2plY3RzIiwic3RhdHMiLCJzdW1tYXJ5Q2FyZHMiLCJ0cm9waGllcyIsImxpbmtzIiwiZnVuIiwiY2hhbmdlbG9nIiwidmlzaXRvcnMiXSwiZnVuRmFjdCI6IlVuZSBwZXRpdGUgcGFzc2lvbiBEMjAuIiwicXVvdGUiOiIiLCJjaGFuZ2Vsb2dJbWFnZVVybCI6IiIsImVtYmVkQ29uZmlnIjp0cnVlfQ -->

