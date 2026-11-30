import math
import os

from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)
app.json.ensure_ascii = False  # mostra acentos normalmente no JSON


def c_para_f(c):
    return c * 9 / 5 + 32


def f_para_c(f):
    return (f - 32) * 5 / 9


def indice_de_calor_f(t, rh):
    """Índice de calor (NWS) em °F. t = temperatura (°F), rh = umidade (%)."""
    simples = 0.5 * (t + 61.0 + (t - 68.0) * 1.2 + rh * 0.094)
    if (simples + t) / 2 < 80:
        return simples
    return (
        -42.379
        + 2.04901523 * t
        + 10.14333127 * rh
        - 0.22475541 * t * rh
        - 6.83783e-3 * t * t
        - 5.481717e-2 * rh * rh
        + 1.22874e-3 * t * t * rh
        + 8.5282e-4 * t * rh * rh
        - 1.99e-6 * t * t * rh * rh
    )


def classificar(hi_f):
    if hi_f < 80:
        return "Sem risco relevante", "Hidrate-se normalmente."
    if hi_f < 90:
        return "Atenção", "Fadiga possível com exposição prolongada."
    if hi_f < 103:
        return "Cuidado extremo", "Câimbras e exaustão possíveis. Beba água e faça pausas."
    if hi_f < 125:
        return "Perigo", "Risco de exaustão e insolação. Evite esforço ao sol."
    return "Perigo extremo", "Risco alto de insolação. Evite exposição."


@app.route("/api/indice")
def api_indice():
    try:
        temp_c = float(request.args["temp"])
        umidade = float(request.args["umidade"])
    except (KeyError, ValueError):
        return jsonify(erro="Informe temp (°C) e umidade (%) numéricos."), 400
    if not (0 <= umidade <= 100):
        return jsonify(erro="Umidade deve estar entre 0 e 100."), 400
    hi_f = indice_de_calor_f(c_para_f(temp_c), umidade)
    nivel, orientacao = classificar(hi_f)
    return jsonify(
        temperatura_c=temp_c,
        umidade=umidade,
        indice_de_calor_c=round(f_para_c(hi_f), 1),
        nivel=nivel,
        orientacao=orientacao,
    )


@app.route("/health")
def health():
    return jsonify(status="ok")


PAGINA = """
<!doctype html>
<html lang="pt-br"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Índice de Calor</title>
<style>
 body{font-family:system-ui,sans-serif;max-width:420px;margin:2rem auto;padding:0 1rem}
 input,button{width:100%;padding:.6rem;margin:.3rem 0;font-size:1rem}
 #res{margin-top:1rem;padding:1rem;border-radius:8px;background:#f2f2f2}
</style></head><body>
<h1>Índice de Calor</h1>
<p>Calcule a sensação térmica e o risco à saúde.</p>
<input id="t" type="number" step="0.1" placeholder="Temperatura (°C)">
<input id="u" type="number" step="1" placeholder="Umidade relativa (%)">
<button onclick="calcular()">Calcular</button>
<div id="res" hidden></div>
<script>
async function calcular(){
  const t=document.getElementById('t').value, u=document.getElementById('u').value;
  const r=await fetch(`/api/indice?temp=${t}&umidade=${u}`);
  const d=await r.json(), el=document.getElementById('res');
  el.hidden=false;
  el.textContent = r.ok
    ? `${d.indice_de_calor_c} °C (sensação) - ${d.nivel}. ${d.orientacao}`
    : d.erro;
}
</script></body></html>
"""


@app.route("/")
def home():
    return render_template_string(PAGINA)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
