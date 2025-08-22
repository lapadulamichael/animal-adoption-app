# Copyright 2024 <Michael Lapadula LAP67010405>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from flask import Flask
from flask import render_template
from flask import g
from flask import redirect
from flask import url_for
from .database import Database
import random
from flask import request


app = Flask(__name__, static_url_path="", static_folder="static")

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        g._database = Database()
    return g._database


# Route pour le formulaire (si nécessaire)
@app.route('/form')
def form():
    # À remplacer par le contenu de votre formulaire
    return render_template('form.html')


@app.route('/')
def home():
    db = get_db()
    animaux = db.get_animaux()
    animaux_random = random.sample(animaux, 5)
    return render_template('accueil.html', animaux=animaux_random)

@app.route('/search', methods=['POST'])
def search():
    query = request.form.get('query')
    if query:
        return redirect(url_for('search_results', query=query))
    else:
        return redirect(url_for('home'))

@app.route('/search/resultat', methods=['GET'])
def search_results():
    query = request.args.get('query')

    animaux_filtered = []
    if query:
        db = get_db()
        animaux = db.get_animaux()

        for animal in animaux:
            if (query.lower() in animal['nom'].lower() or
                query.lower() in animal['espece'].lower() or
                query.lower() in animal['race'].lower() or
                query.lower() in str(animal['age']).lower() or
                query.lower() in animal['description'].lower() or
                query.lower() in animal['courriel'].lower() or
                query.lower() in animal['adresse'].lower() or
                query.lower() in animal['ville'].lower() or
                query.lower() in animal['cp'].lower()):
                animaux_filtered.append(animal)

    return render_template('resultat.html', animaux=animaux_filtered, query=query)

@app.route('/animal/<int:animal_id>')
def animal(animal_id):
    db = get_db()
    animal = db.get_animal(animal_id)
    if animal:
        return render_template('page_animal.html', animal=animal)
    else:
        return "Cette page n'existe pas (cherchez avec l'ID d'un animal existant)", 404

@app.route('/submit-adoption', methods=['POST'])
def submit_adoption():
    nom = request.form['nom']
    espece = request.form['espece']
    race = request.form['race']
    age = request.form['age']
    description = request.form['description']
    courriel = request.form['courriel']
    adresse = request.form['adresse']
    ville = request.form['ville']
    cp = request.form['cp']

    db = get_db()
    connection = db.get_connection()
    cursor = connection.cursor()
    cursor.execute('''
        INSERT INTO animaux (nom, espece, race, age, description, courriel, adresse, ville, cp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (nom, espece, race, age, description, courriel, adresse, ville, cp))
    connection.commit()
    connection.close()

    return redirect(url_for('animal', animal_id=cursor.lastrowid))
