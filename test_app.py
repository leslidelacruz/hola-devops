from app import app


def test_pagina_principal_responde():
    cliente = app.test_client()
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200


def test_pagina_dice_hola_mundo():
    cliente = app.test_client()
    respuesta = cliente.get("/")
    assert "Hola, Mundo" in respuesta.get_data(as_text=True)
