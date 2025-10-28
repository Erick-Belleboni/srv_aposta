from flask import render_template
from flask import Flask, request

resultado_do_jogo = {
    "timea": 3,
    "timeb": 0
}

app=Flask(__name__)

@app.get("/")
def get_form_aposta():
    return render_template("form_aposta.html") 

@app.post("/conferir_aposta")
def post_conferir_aposta():
    golsa = int(request.form["golsa"])
    golsb = int(request.form["golsb"])

    vencedor = golsa == resultado_do_jogo["timea"] and golsb == resultado_do_jogo["timeb"]
    
    return render_template("resposta_aposta.html", venceu=vencedor)
