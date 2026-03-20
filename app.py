import sys
from pathlib import Path

ROOT = Path.cwd().parent

if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from src.predictions import return_prediction
from src.load_model import load_iris_model
from src.load_scaler import load_iris_scaler
from flask import Flask, request, jsonify, render_template, session, url_for, redirect
from wtforms import StringField, SubmitField
from flask_wtf import FlaskForm




BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__, template_folder=str(BASE_DIR / "templates"))
app.config["SECRET_KEY"] = "secretkey" # On s'assure que la personne qui rempli le formulaire verra le resultat sur la page suivante


class FlowerForm(FlaskForm):

    sep_len = StringField('Longueur du sépale') #TextField est un champ ou boite que l'utilisateur verra sur la page html
    sep_wid = StringField('Largeur du sépale')
    pet_len = StringField('Longueur du pétale')
    pet_wid = StringField('Largeur du pétale')

    submit = SubmitField("Prédire le type de fleur") # bouton 


@app.route("/",methods=['GET','POST']) #On crée la page d'accueil
def index():
    form = FlowerForm() #On instancie notre formulaire

    if form.validate_on_submit():

        #On récupère tous les points de données texte et on les sauvegarde dans la session actuelle
        session["sep_len"] = form.sep_len.data
        session["sep_wid"] = form.sep_wid.data
        session["pet_len"] = form.pet_len.data
        session["pet_wid"] = form.pet_wid.data

        return redirect(url_for("prediction"))
    
    return render_template('home.html',form=form)# on lui demande d'afficher le template home.html il va le chercher dans le dossier template



flower_model = load_iris_model()
flower_scaler = load_iris_scaler()



@app.route('/prediction')
def prediction():
  
  content = {}

  content['sepal_length'] = float(session['sep_len'])
  content['sepal_width'] = float(session['sep_wid'])
  content['petal_length'] = float(session['pet_len'])
  content['petal_width'] = float(session['pet_wid'])

  results = return_prediction(flower_model,flower_scaler,content)

  return render_template('prediction.html',results=results)




if __name__ == '__main__':
    app.run(debug=True,port=5001)


