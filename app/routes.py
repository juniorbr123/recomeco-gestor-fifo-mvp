from datetime import date
from flask import Blueprint, jsonify, request
from app.models import Familia
from app.services import EstoqueService

bp = Blueprint("main", __name__)
service = EstoqueService()

service.cadastrar_lote("Leite Integral UHT 1L", "perecivel", 24, date(2027, 1, 15))
service.cadastrar_lote("Arroz Tipo 1 5kg", "nao_perecivel", 65, date(2027, 6, 10))
service.registrar_familia(Familia("FAM-014", "Ana Paula Souza", "***.458.91*-**", "09h-10h"))


@bp.get("/health")
def health():
    return jsonify({"status": "ok", "app": "Recomeço Gestor FIFO"}), 200


@bp.get("/api/estoque")
def listar_estoque():
    lotes = service.listar_fifo()
    return jsonify([
        {
            "id": l.id,
            "descricao": l.descricao,
            "quantidade": l.quantidade,
            "validade": l.validade.isoformat(),
            "prioridade": l.nivel_prioridade(),
        }
        for l in lotes
    ]), 200


@bp.post("/api/entregas")
def realizar_entrega():
    dados = request.get_json(silent=True) or {}
    try:
        resultado = service.confirmar_entrega(
            codigo_familia=dados.get("codigo_familia", ""),
            lote_id=int(dados.get("lote_id", 0)),
        )
        return jsonify({"mensagem": "Entrega registrada com sucesso", **resultado}), 200
    except ValueError as exc:
        return jsonify({"erro": str(exc)}), 400
