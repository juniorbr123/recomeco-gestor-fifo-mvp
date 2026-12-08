from datetime import date
from flask import Blueprint, jsonify, redirect, render_template, request, url_for
from app.models import Familia
from app.services import EstoqueService

bp = Blueprint("main", __name__)
service = EstoqueService()

service.cadastrar_lote("Leite Integral UHT 1L", "perecivel", 24, date(2027, 1, 15))
service.cadastrar_lote("Arroz Tipo 1 5kg", "nao_perecivel", 65, date(2027, 6, 10))
service.registrar_familia(Familia("FAM-014", "Ana Paula Souza", "***.458.91*-**", "09h-10h"))
service.registrar_familia(Familia("FAM-021", "Carlos Eduardo Lima", "***.712.30*-**", "10h-11h"))


@bp.get("/")
def tela_estoque():
    return render_template("estoque.html", lotes=service.listar_fifo())


@bp.get("/operacao")
def tela_operacao():
    janela = request.args.get("janela", "09h-10h")
    lotes = service.listar_fifo()
    primeiro_id = lotes[0].id if lotes else 0
    return render_template(
        "operacao.html",
        familias=service.listar_familias_por_janela(janela),
        janela_atual=janela,
        primeiro_lote_id=primeiro_id,
        erro=request.args.get("erro"),
    )


@bp.post("/lotes/novo")
def criar_lote_web():
    try:
        validade = date.fromisoformat(request.form.get("validade", ""))
        service.cadastrar_lote(
            descricao=request.form.get("descricao", ""),
            categoria="nao_perecivel",
            quantidade=int(request.form.get("quantidade", 0)),
            validade=validade,
        )
        return redirect(url_for("main.tela_resultados", msg="Novo lote registrado no estoque FIFO."))
    except ValueError as exc:
        return redirect(url_for("main.tela_operacao", erro=str(exc)))


@bp.post("/entregas/confirmar")
def confirmar_entrega_web():
    try:
        res = service.confirmar_entrega(
            codigo_familia=request.form.get("codigo_familia", ""),
            lote_id=int(request.form.get("lote_id", 0)),
        )
        msg = f"Entrega confirmada para {res['familia']}. Saldo restante: {res['saldo_restante']} un."
        return redirect(url_for("main.tela_resultados", msg=msg))
    except ValueError as exc:
        return redirect(url_for("main.tela_operacao", erro=str(exc)))


@bp.get("/resultados")
def tela_resultados():
    familias = service.listar_familias_por_janela("09h-10h") + service.listar_familias_por_janela("10h-11h")
    atendidas = sum(1 for f in familias if f.retirado_ciclo)
    return render_template(
        "resultados.html",
        mensagem=request.args.get("msg"),
        total_lotes=len(service.listar_fifo()),
        atendidas=atendidas,
    )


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
