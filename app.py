import os
import gradio as gr
import ollama
from pypdf import PdfReader
from docx import Document

MODELE = "llama3.2"
MAX_CARACTERES = 12000


def lire_fichier(chemin):
    extension = os.path.splitext(chemin)[1].lower()

    if extension in (".txt", ".md"):
        with open(chemin, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()

    if extension == ".pdf":
        lecteur = PdfReader(chemin)
        texte = ""
        for page in lecteur.pages:
            texte += (page.extract_text() or "") + "\n"
        return texte

    if extension == ".docx":
        doc = Document(chemin)
        return "\n".join(p.text for p in doc.paragraphs)

    return ""


def generer(fichiers, texte_libre, consigne):
    try:
        contenu = ""

        for f in fichiers or []:
            chemin = f if isinstance(f, str) else f.name
            nom = os.path.basename(chemin)
            texte = lire_fichier(chemin).strip()
            if texte:
                contenu += f"\n\n=== Fichier : {nom} ===\n{texte}"

        if texte_libre and texte_libre.strip():
            contenu += f"\n\n=== Texte collé ===\n{texte_libre.strip()}"

        if not contenu.strip():
            return "Ajoute au moins un fichier (PDF, Word, TXT) ou colle un texte."

        avertissement = ""
        if len(contenu) > MAX_CARACTERES:
            contenu = contenu[:MAX_CARACTERES]
            avertissement = "(Attention : le texte était trop long, seule la première partie a été utilisée.)\n\n"

        if not consigne or not consigne.strip():
            consigne = "Fais un résumé clair, donne les idées principales et crée 5 questions de révision."

        reponse = ollama.chat(
            model=MODELE,
            messages=[
                {
                    "role": "user",
                    "content": f"{consigne}\n\nVoici les documents :\n{contenu}",
                }
            ],
        )
        return avertissement + reponse["message"]["content"]

    except Exception as e:
        return f"Erreur : {e}\n\nVérifie qu'Ollama est lancé et que le modèle '{MODELE}' est installé."


with gr.Blocks(title="Résumeur de cours") as demo:
    gr.Markdown("# Résumeur de cours\nImporte plusieurs fichiers et l'IA génère un résumé.")

    fichiers = gr.Files(
        label="Fichiers (PDF, Word, TXT, MD)",
        file_types=[".pdf", ".docx", ".txt", ".md"],
        file_count="multiple",
    )
    texte_libre = gr.Textbox(label="Ou colle un texte ici", lines=6)
    consigne = gr.Textbox(
        label="Consigne (facultatif)",
        placeholder="Ex : fais une fiche de révision avec 10 questions",
    )
    bouton = gr.Button("Générer", variant="primary")
    sortie = gr.Textbox(label="Résultat", lines=18)

    bouton.click(generer, inputs=[fichiers, texte_libre, consigne], outputs=sortie)

demo.launch()