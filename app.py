import os
import json
from flask import Flask, jsonify, request
from flask_cors import CORS
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Nota: Certifique-se de que o CRONOGRAMA_SCHEMA no seu config.py 
# aceite mapear os dias da semana para strings descritivas simples.
from config import CRONOGRAMA_SCHEMA, SYSTEM_INSTRUCTION


# CONFIG GEMINI
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(
    api_key=GEMINI_API_KEY
)

# FLASK
app = Flask(__name__)
CORS(app)

# GERAR CRONOGRAMA
def generate_schedule(
        materias,
        horas_por_dia,
        periodo,  # <-- Novo parâmetro adicionado
        dias_disponiveis
):
    lista_materias = ", ".join(materias)
    lista_dias = ", ".join(dias_disponiveis)
    
    # Prompt atualizado para incluir a restrição de período/turno
    conteudo_prompt = f"""
    Crie um cronograma de estudos estruturado e realista.
    
    Matérias para distribuir:
    {lista_materias}
    
    Tempo disponível:
    {horas_por_dia} horas por dia, especificamente no período da {periodo}.
    
    Dias da semana disponíveis:
    {lista_dias}
    
    Regras cruciais:
    1. Distribua as matérias de forma equilibrada entre os dias escolhidos.
    2. Monte a rotina encaixando as atividades estritamente dentro do período informado ({periodo}). 
       Exemplo: Se o período for "noite", sugira horários ou rotinas noturnas (ex: 19h às 21h).
    3. Inclua pausas de descanso (ex: técnica Pomodoro) e momentos de revisão dentro do tempo estipulado.
    4. Considere e organize apenas os dias que foram explicitamente marcados como disponíveis.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=conteudo_prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            response_mime_type="application/json",
            response_schema=CRONOGRAMA_SCHEMA
        )
    )

    return response.text

# ROTA PRINCIPAL
@app.route("/")
def root():
    return jsonify({
        "status":"success",
        "message": "API Gerador de Cronograma funcionando",
        "version":"1.0"
    }), 200

# GERAR CRONOGRAMA (POST)
@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    if not data:
        return jsonify({
            "status":"error",
            "message": "Envie um JSON válido."
        }), 400

    materias = data.get("materias", [])
    horas = data.get("horas_por_dia")
    periodo = data.get("periodo")  # <-- Capturando o novo campo do front-end
    dias = data.get("dias_disponiveis", [])
    
    # Validações dos campos obrigatórios
    if not materias:
        return jsonify({
            "status":"error",
            "message": "Informe pelo menos uma matéria."
        }), 400
    if not horas:
        return jsonify({
            "status":"error",
            "message": "Informe a quantidade de horas por dia."
        }), 400
    if not periodo:
        return jsonify({
            "status":"error",
            "message": "Informe o período do dia disponível."
        }), 400
    if not dias:
        return jsonify({
            "status":"error",
            "message": "Informe os dias disponíveis na semana."
        }), 400
        
    try:
        # Passando o período para a função de geração
        cronograma_json = generate_schedule(
            materias,
            horas,
            periodo,
            dias
        )
        cronograma = json.loads(cronograma_json)
        
        return jsonify({
            "status":"success",
            "materias": materias,
            "horas_por_dia": horas,
            "periodo": periodo,
            "dias": dias,
            "cronograma": cronograma
        }), 200
    
    except Exception as e:
        return jsonify({
            "status":"error",
            "message": "Muitas solicitações 😵‍💫 Aguarde alguns segundos e tente novamente."
        }), 500

# RODAR SERVIDOR
if __name__ == "__main__":
    app.run(debug=True)