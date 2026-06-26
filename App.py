from flask import Flask,render_template,request 
from nltk.corpus import wordnet 

app = Flask(__name__)

@app.route('/',methods=['GET','POST'])
def index():
    word = ''
    synonyms = []
    antonyms = []
    definitions = []
    if request.method == 'POST':
        word = request.form['word']
        for syn in wordnet.synsets(word):
            definitions.append(syn.definition())
            for lemma in syn.lemmas():
                synonyms.append(lemma.name().replace('_',' '))
                if lemma.antonyms():
                    antonyms.append(lemma.antonyms()[0].name().replace('_',' '))
    return render_template('index.html',word=word,synonyms=sorted(synonyms), antonyms=sorted(antonyms),definitions=definitions)   
if __name__ == '__main__':
    app.run(debug=True)                