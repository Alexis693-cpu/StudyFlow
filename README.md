# Résumeur de cours

Un petit outil IA qui lit plusieurs fichiers de cours en même temps et génère un résumé, des idées principales et des questions de révision. Il fonctionne **en local** grâce à Ollama : pas de clé API, pas de compte, et tes cours restent sur ton ordinateur.

## Fonctionnalités

- Import de **plusieurs fichiers à la fois** : PDF, Word (.docx), TXT et Markdown (.md)
- Possibilité de coller un texte directement
- Consigne personnalisable (fiche de révision, quiz, résumé court, etc.)
- Fonctionne hors ligne avec une IA locale

## Prérequis

- [Python](https://www.python.org/downloads/) 3.10 ou plus récent
- [Ollama](https://ollama.com) installé

## Installation

1. Télécharge le projet :

```bash
git clone [https://github.com/TON-PSEUDO/resumeur-de-cours.git](https://github.com/TON-PSEUDO/resumeur-de-cours.git)
cd resumeur-de-cours
```

2. Télécharge le modèle d'IA :

```bash
ollama pull llama3.2
```

3. Installe les dépendances :

```bash
py -m pip install -r requirements.txt
```

## Utilisation

1. Vérifie qu'Ollama est lancé.
2. Lance l'application :

```bash
python app.py
```

3. Ouvre l'adresse affichée dans le terminal, généralement :

```text
http://127.0.0.1:7861
```

4. Ajoute tes fichiers (ou colle un texte), écris une consigne si tu veux, puis clique sur **Générer**.

## Limites

- Les PDF doivent contenir du **vrai texte** : les PDF scannés et les images ne sont pas lus.
- Les textes très longs sont coupés à 12 000 caractères pour garder une réponse rapide.
- La qualité du résumé dépend du modèle local utilisé.

## Technologies

- Python
- Gradio (interface web)
- Ollama + Llama 3.2 (IA locale)
- pypdf et python-docx (lecture des fichiers)

## Idées d'amélioration

- Lecture des images et des PDF scannés
- Export du résultat en PDF
- Choix du modèle depuis l'interface