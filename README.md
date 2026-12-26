# Dashboard de Production Éléctrique en France

Ce projet est un dashboard interactif qui permet de visualiser l'évolution de la production d'électricité en France par filière et par région, de 2011 à 2023. Conçu en Python avec le framework Dash, il offre une vue d'ensemble sur les données énergétiques publiées par Enedis.

# User Guide

- Prérequis

    - Assurez-vous que Python est installé. Pour vérifier, exécutez la commande suivante :

        `python --version`

        Si Python n'est pas installé, téléchargez-le depuis le site officiel de Python.

    - Ce projet utilise plusieurs bibliothèques Python, notamment Dash, Plotly, Pandas, etc. Un fichier `requirements.txt` est inclus pour simplifier l'installation de ces dépendances.

- Installation

    - Cloner le dépôt Git en utilisant la commande suivante dans le terminal:

        `git clone https://git.esiee.fr/senechav/myproject.git`

    - Allez dans le dossier principal du projet :

        `cd chemin/vers/le/projet`
    
    - Lancer l'installation des bibliothèques additionnelles dans un terminal avec la commande:
    
        `$ python -m pip install -r requirements.txt`

- Lancement du Dashboard

    - Lancez le fichier `main.py` pour démarrer le serveur Dash en utilisant la commande suivante :

        `python main.py`

    - Une fois le serveur lancé, ouvrez votre navigateur et allez à l'adresse suivante :

        `http://127.0.0.1:8051`
        
        Vous devriez voir la page d'accueil du dashboard s'afficher.

- Navigation dans le dashboard

    Le dashboard est structuré en plusieurs onglets pour faciliter la navigation. Voici les principales sections :

    - Accueil : Page d'accueil du dashboard présentant un aperçu général.
    - Graphe1, Graphe2, etc. : Pages contenant différentes visualisations des données énergétiques.
    - Maps : Carte interactive montrant la répartition géographique des données.
    - Histogramme : Histogramme interactif présentant des comparaisons entre différentes filières énergétiques.

    Chaque onglet correspond à un fichier dans le dossier `src/pages`, ce qui permet de maintenir le code organisé.

# Data

- Source des données

    Les données utilisées dans ce projet proviennent de `data.gouv.fr`, publiées par Enedis. Ces données fournissent des informations détaillées sur la production d'électricité annuelle en France, par filière énergétique et par région/département. Les données sont disponibles jusqu'en 2023 et sont organisées de manière à permettre des analyses par type de filière énergétique et par zone géographique.

    Lien vers les données originales : https://www.data.gouv.fr/fr/datasets/production-electrique-annuelle-par-filiere-a-la-maille-commune/

- Nettoyage et préparation des données

    Le fichier `cleaned_data.csv` est un fichier préparé et nettoyé pour assurer sa compatibilité avec les composants graphiques du dashboard. Les données brutes ont été nettoyées pour supprimer les éventuelles valeurs manquantes ou anormales et sont organisées pour faciliter l’agrégation par année et par filière.

- Description des données

    Les données sont stockées dans le fichier data/cleaned/cleaned_data.csv. Voici les principales colonnes de ce fichier et ce qu’elles représentent :

    - Année : Année de production (de 2011 à 2023).
    - Commune/Département/Région de France.
    - Filières énergétiques :
        - Energie produite annuelle Photovoltaïque Enedis (MWh) : Production annuelle d'énergie solaire (photovoltaïque).
        - Energie produite annuelle Eolien Enedis (MWh) : Production annuelle d'énergie éolienne.
        - Energie produite annuelle Hydraulique Enedis (MWh) : Production annuelle d'énergie hydraulique.
        - Energie produite annuelle Bio Energie Enedis (MWh) : Production annuelle d'énergie biologique.
        - Energie produite annuelle Cogénération Enedis (MWh) : Production annuelle d'énergie par cogénération.
        - Energie produite annuelle Autres filières Enedis (MWh) : Production annuelle d'énergie par d'autres filières non spécifiques.
    - Coordonnées géographique.

    Ces données permettent d'explorer les tendances de production d'énergie par filière et d'analyser l'évolution énergétique sur plus de 10 ans. Chaque ligne du fichier représente une année de production pour une certaine commune de France.

# Developer Guide

- Architecture du code

    Le projet est structuré de manière modulaire afin de faciliter l'ajout, la modification et la suppression de composants. L'application Dash est organisée autour des dossiers suivants :

    - `main.py` : Point d’entrée principal du projet, qui configure l'instance Dash et crée le layout global du dashboard.
    - `src/components/` : Contient les composants réutilisables du dashboard, comme le header, le footer et la barre de navigation (Navbar).
    - `src/pages/` : Contient les différentes pages du dashboard, chacune organisée en un fichier séparé (ex. `accueil.py`, `graphe1.py`, etc.). Chaque page dispose d'un layout spécifique et peut contenir des callbacks pour rendre les graphiques interactifs.
    - `data/` : Contient les données nettoyées, dans un fichier `cleaned_data.csv` utilisé pour générer les graphiques du dashboard.

    Voici un diagramme de l'architecture du code, créé avec Mermaid pour illustrer les relations entre les différents fichiers :

```mermaid
    graph TD;
    main.py --> Header
    main.py --> Navbar
    main.py --> Footer
    Navbar --> Accueil
    Navbar --> Graphe1
    Navbar --> Graphe2
    Navbar --> Maps
    Navbar --> Histogramme
```

- Ajouter une page

    - Créer un nouveau fichier dans `src/pages/` avec un nom représentatif, par exemple `nouvelle_page.py`.

    - Définir un layout dans ce fichier avec `html.Div()` ou d'autres composants Dash:
    
    ```python
    # src/pages/nouvelle_page.py
    from dash import html

    layout = html.Div([
        html.H1("Nouvelle Page"),
        html.P("Contenu de la nouvelle page")
    ])
    ```

    - Ouvrez `Navbar.py` et ajoutez un nouvel onglet dans la barre de navigation, pointant vers le layout de la nouvelle page:

    ```python
    # src/components/navbar.py
    import src.pages.nouvelle_page as nouvelle_page

    dcc.Tab(label='Nouvelle Page', children=[nouvelle_page.layout]),
    ```

- Ajouter un graphique à une page

    - Chargez les données pertinentes pour le graphique dans le fichier de la page cible (par exemple, df = pd.read_csv(...)).

    - Utilisez Plotly pour générer le graphique:

    ```python
    import plotly.express as px
    fig = px.bar(df, x='Année', y='Production')
    ```

    - Ajoutez le graphique au layout de la page en utilisant dcc.Graph :

    ```python
    layout = html.Div([
    html.H1("Nouvelle Page avec Graphique"),
    dcc.Graph(figure=fig)
    ])
    ```

    - Si le graphique est interactif, ajoutez des callbacks pour gérer les interactions utilisateur (comme dans graphe1.py).

# Rapport d'analyse

Le tableau de bord présente une analyse approfondie de la production d’électricité en France de 2011 à 2023. Voici les principales conclusions extraites des données :

## 1. Croissance de la Production Électrique par Filière

- Photovoltaïque : La production d'électricité solaire a montré une croissance spectaculaire. Elle a été multipliée par 13, passant de 1,37 million de MWh en 2011 à environ 18 millions de MWh en 2023. Cette augmentation est particulièrement marquée à partir de 2020, en lien avec le développement continu des énergies renouvelables en France.

- Éolienne : La production d'énergie éolienne a quadruplé entre 2011 et 2023, atteignant 40,8 millions de MWh en 2023 malgré des baisses ponctuelles en 2021 et 2022. Cela reflète l’expansion constante du parc éolien français, bien que certains aléas climatiques et économiques aient pu ralentir la progression certains années.

- Bioénergie : Bien que la production issue de la bioénergie ait doublé, elle a connu une légère baisse en 2023 après un pic en 2022. Cela pourrait être dû à des variations dans les ressources disponibles ou à des ajustements dans les stratégies énergétiques.

- Hydraulique : La production hydraulique a été relativement stable avec une légère augmentation, atteignant environ 4,76 millions de MWh en 2023 après un pic en 2020. Cette filière étant plus mature en France, les variations sont principalement influencées par les conditions climatiques.

- Cogénération : Après une baisse initiale jusqu'en 2014, la production par cogénération a repris une tendance à la hausse. En 2023, elle est proche de son niveau initial en 2011 avec des variations limitées, montrant la résilience de cette technologie.

- Autres Filières : Bien que ces filières aient représenté une faible part de la production totale en 2011, elles ont connu une croissance notable, passant de 30 000 MWh à 636 000 MWh en 2023, une augmentation multipliée par 21. Cette hausse pourrait être attribuée à l’adoption de nouvelles technologies de production.

## 2. Variation Régionale et Locale de la Production

La production d'électricité varie considérablement selon les régions et départements. Le tableau de bord permet d'analyser en détail ces variations, mettant en évidence que :

Les régions dotées de conditions favorables pour l'éolien (notamment les régions côtières) montrent des productions plus élevées dans ce domaine.
La production photovoltaïque est particulièrement élevée dans le sud de la France, en lien avec l’ensoleillement important.
Les régions montagneuses, notamment les Alpes, concentrent une large part de la production hydraulique en raison de leur potentiel en barrages et réservoirs.

## 3. Évolution des Capacités de Production

On observe une forte augmentation du nombre de sites de production à travers toutes les filières. L'engagement de la France pour une transition énergétique s'est traduit par des politiques encourageant la décentralisation et la diversification des sources d'énergie, surtout pour le solaire et l'éolien.

## 4. Perspectives et Implications

Les tendances observées indiquent une forte croissance des énergies renouvelables, avec un soutien constant des pouvoirs publics pour atteindre les objectifs de neutralité carbone d'ici 2050. Cependant, l’intermittence de certaines énergies (comme l’éolien et le solaire) souligne l'importance d'une gestion efficace de la demande et d'un réseau énergétique capable de s’adapter aux fluctuations.

## 5. Conclusion
Le tableau de bord met en lumière la progression de la France dans sa transition énergétique, montrant des progrès importants tout en illustrant les défis à venir pour optimiser et stabiliser la production. Ces données offrent des pistes pour les décideurs afin de renforcer les politiques publiques et d’ajuster les stratégies de développement selon les spécificités régionales et technologiques.

# Copyright

## Déclaration de Travail et Assistance de l'IA

Je soussigné(e), Vladislav Senechal et Baptiste Ribeyrol, déclare sur l'honneur que le code fourni dans ce projet a été produit par nous-mêmes, avec l’aide de bibliothèques standard dans l'écosystème Python (par exemple, pandas, matplotlib, plotly, etc.), conformément à leurs licences respectives. Pour ce projet, nous avons également utilisé ChatGPT pour nous assister dans l'écriture du code, en particulier pour la création de visualisations interactives, et pour résoudre certains problèmes techniques.

### 1. Assistance fournie par ChatGPT

- **Aide à l'écriture du code pour la carte** : ChatGPT a joué un rôle dans la rédaction de certaines parties du code de visualisation, notamment en fournissant des conseils sur l'utilisation des bibliothèques plotly et matplotlib pour créer des graphiques interactifs et optimisés.
- **Résolution d’erreurs et clarification de concepts** : Nous avons consulté ChatGPT pour diagnostiquer et corriger des erreurs de syntaxe et de logique dans le code, ainsi que pour obtenir des explications sur certaines méthodes, principalement pour les manipulations de données et les visualisations avancées.
- **Optimisation et meilleures pratiques** : L'IA a également fourni des suggestions pour optimiser notre code et nous a guidés dans les bonnes pratiques de structuration de notre projet Python, améliorant la lisibilité et la fluidité de l'application.

### 2. Déclarations sur l’usage des bibliothèques externes

- **pandas** : Utilisé pour la manipulation et le filtrage des données, y compris les opérations de nettoyage et d'agrégation de données.
- **plotly** : Utilisés pour la création de graphiques et visualisations interactives ; l'intégration avec plotly a bénéficié de l'assistance de ChatGPT pour certaines fonctionnalités.
- **geopandas** : Utilisés pour la manipulation de données géographiques, et pour certaines opérations géospatiales (comme l'intégration de cartes ou de données de localisation).
- **dash** : Utilisé pour la création de l'interface web interactive, permettant d'intégrer graphiques et filtres dynamiques dans le tableau de bord.

### 3. Déclaration de non-plagiat

Tout le code a été spécifiquement développé pour ce projet, avec une assistance ponctuelle de ChatGPT pour la rédaction du code et la résolution de problèmes spécifiques. Cette assistance a principalement concerné l'optimisation des graphiques interactifs et les meilleures pratiques en matière de structure de code.

Je m'engage à respecter l'intégrité académique et à veiller à ce que tout emprunt soit dûment référencé selon les règles en vigueur.
