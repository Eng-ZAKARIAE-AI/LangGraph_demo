# Projet SMA TP9 : Intégration de LangGraph avec Gemini LLM

Ce projet démontre l'utilisation de **LangGraph** pour créer des workflows d'agents conversationnels intelligents en utilisant l'API **Google Gemini**. Il couvre les concepts fondamentaux tels que les graphes simples, la gestion de la mémoire (persistance) et l'utilisation d'outils externes (Tool Calling).

## Fonctionnalités

Le projet est divisé en trois questions principales, chacune illustrant une capacité spécifique de LangGraph :

1.  **Graphe Simple (`graph_simple.py`)** : Un cycle de base entre l'utilisateur et le chatbot utilisant le modèle Gemini.
2.  **Graphe avec Mémoire (`graph_memory.py`)** : Utilise `InMemorySaver` pour maintenir un historique de conversation via un `thread_id`, permettant au chatbot de se souvenir des interactions précédentes (ex: le nom de l'utilisateur).
3.  **Graphe avec Outils (`graph_tools.py`)** : Un agent capable de décider dynamiquement d'appeler des outils externes (météo, recherche web, etc.) en fonction de la requête de l'utilisateur.

## Configuration requise

- Python 3.11 ou supérieur
- Une clé API Google Gemini (configurée dans un fichier `.env`)
- Clés API pour les outils optionnels (ex: Tavily pour la recherche web)

## Installation

1.  **Cloner le dépôt** (ou copier les fichiers).
2.  **Installer les dépendances** :
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configurer les variables d'environnement** :
    Créez un fichier `.env` à la racine du projet et ajoutez vos clés :
    ```env
    GEMINI_API_KEY=votre_cle_gemini_ici
    TAVILY_API_KEY=votre_cle_tavily_ici (optionnel)
    ```

## Structure du Projet

- `main.py` : Point d'entrée pour exécuter les tests des trois types de graphes.
- `src/` :
    - `config.py` : Configuration centrale du modèle LLM (Gemini 3 Flash Preview).
    - `graph_simple.py` : Implémentation du graphe de base.
    - `graph_memory.py` : Implémentation du graphe avec gestion de l'état (mémoire).
    - `graph_tools.py` : Implémentation de l'agent avec Tool Calling.
    - `tools/custom_tools.py` : Définition des outils personnalisés (Météo, Recherche, etc.).
- `tests/api_test.py` : Script pour vérifier la validité de la clé API Gemini.

## Utilisation

Pour lancer les démonstrations des trois questions, exécutez simplement :

```bash
python main.py
```

## Modèle Utilisé

Le projet est configuré pour utiliser le modèle **`gemini-3-flash-preview`** via la bibliothèque `langchain-google-genai`. Ce modèle offre un excellent équilibre entre vitesse, coût et capacités de raisonnement pour les agents.
