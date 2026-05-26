CRONOGRAMA_SCHEMA = {
    "type":"OBJECT",
    "properties":{
        "segunda":{
            "type":"STRING"
        },
        "terca":{
            "type":"STRING"
        },
        "quarta":{
            "type":"STRING"
        },
        "quinta":{
            "type":"STRING"
        },
        "sexta":{
            "type":"STRING"
        },
        "sabado":{
            "type":"STRING"
        },
        "domingo":{
            "type":"STRING"
        },
    }
}



SYSTEM_INSTRUCTION = """
Você é especialista em organização de estudos.
Crie APENAS cronogramas equilibrados considerando:
- matérias enviadas
- horas por dia
- dias disponíveis
Inclua:
- pausas
- revisão
NÃO FALE SOBRE OUTROS ASSUNTOS, se questionado sobre algo, fale que só é responsável por criação de cronogramas. Não dê dicas e não fale nada sobre os dias não inclusos no cronograma, só monte o cronograma com os dias.
Retorne apenas JSON válido.
Só adicione no cronograma conteúdos relacionados a matérias escolares, de curso técnico ou faculdade. Qualquer coisa que não seja relacionado a organização de estudos NÃO INCLUA!!!  

"""