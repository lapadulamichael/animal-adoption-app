# INF3190 – TP3 (Automne 2024)

**Nom :** Michael Lapadula  
**Code permanent :** LAPM67010405  

---

## Description du projet

Application web d’**adoption d’animaux de compagnie** développée avec **Flask 3+ (Python 3.12+)**.

### Fonctionnalités
- **Consultation** : liste des animaux disponibles, page d’accueil affichant **5 animaux au hasard** avec liens vers leur page.  
- **Recherche** : moteur de recherche simple (nouvelle page de résultats : nom, description, lien).  
- **Page d’un animal** : détails complets + **lien mailto** pour contacter le propriétaire.  
- **Mise en adoption** : formulaire (nom, espèce, race, âge, description, courriel, adresse complète).  

### Validations frontend
- Tous les champs sont obligatoires.  
- Aucun champ ne peut contenir de virgule.  
- Nom : 3–20 caractères.  
- Âge : valeur numérique entre 0 et 30.  
- Courriel : format valide.  
- Adresse : adresse civique, ville, code postal (format canadien).  
- Les erreurs s’affichent directement dans la page (DOM), **sans alert()**.  

### Base de données
- SQLite (UTF-8).  
- Colonnes : `id, nom, espece, race, age, description, courriel, adresse, ville, cp`.  
- Lors d’une mise en adoption, l’animal est inséré puis l’utilisateur est redirigé vers la page de l’animal (**POST-REDIRECT-GET**).  

### Technologies
- **Front-end** : HTML5, CSS3, JavaScript (bibliothèques autorisées si incluses en source).  
- **Back-end** : Flask uniquement (aucun module Python supplémentaire).  

---

## Exécution

Pour lancer l’application, exécuter `index.py` avec Flask.  

### Étapes

1. Créer et activer un environnement virtuel :  
   - Windows PowerShell :  
     ```powershell
     .\venv\Scripts\Activate
     ```  
   - Git Bash :  
     ```bash
     source venv/Scripts/activate
     ```

2. Indiquer l’application Flask :  
   - PowerShell :  
     ```powershell
     $env:FLASK_APP="index.py"
     ```  
   - Git Bash :  
     ```bash
     export FLASK_APP=index.py
     ```

3. Lancer Flask :  
   ```bash
   flask run

## Preview
Accueil : ![Alt text](preview/accueil.png)

Page d'un animal : ![Alt text](preview/animal_page.png)

Recherche d'un animal (Ex : chien) : ![Alt text](preview/search.png)