from flask import Blueprint, jsonify, request

from services import eventos_service as service

eventos_bp = Blueprint("eventos", __name__)

@eventos_bp.route("/eventos", methods = ["GET"])
def listar():
    eventos = service.listar_eventos()
    return jsonify([e.para_dict() for e in eventos])

@eventos_bp.route("/eventos", methods = ["POST"])
def criar():
    dados = request.get_json()
    evento = service.criar_evento(
        nome = dados["nome"],
        data_inicio = dados["data_inicio"],
        data_fim = dados["data_fim"],
        local = dados["local"],
        porte = dados["porte"],
        descricao = dados.get("descricao", "")
    )
    return jsonify(evento.para_dict()), 201
