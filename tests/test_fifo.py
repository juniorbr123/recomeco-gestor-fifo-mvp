from datetime import date, timedelta
import pytest
from app import create_app
from app.models import Familia
from app.services import EstoqueService


def test_ordenacao_fifo_prioriza_vencimento_mais_proximo():
    svc = EstoqueService()
    hoje = date(2026, 12, 1)
    svc.cadastrar_lote("Arroz 5kg", "nao_perecivel", 50, hoje + timedelta(days=60), hoje)
    svc.cadastrar_lote("Leite UHT", "perecivel", 20, hoje + timedelta(days=3), hoje)
    svc.cadastrar_lote("Iogurte", "perecivel", 15, hoje + timedelta(days=10), hoje)

    fila = svc.listar_fifo()
    assert [l.descricao for l in fila] == ["Leite UHT", "Iogurte", "Arroz 5kg"]
    assert fila[0].nivel_prioridade(hoje) == "URGENTE"
    assert fila[1].nivel_prioridade(hoje) == "ATENCAO"
    assert fila[2].nivel_prioridade(hoje) == "REGULAR"


def test_rejeita_lote_com_validade_vencida():
    svc = EstoqueService()
    hoje = date(2026, 12, 1)
    with pytest.raises(ValueError, match="Data inválida"):
        svc.cadastrar_lote("Queijo", "perecivel", 5, hoje - timedelta(days=1), hoje)


def test_baixa_atomica_e_bloqueio_duplicidade_mensal():
    svc = EstoqueService()
    hoje = date(2026, 12, 1)
    lote = svc.cadastrar_lote("Leite UHT", "perecivel", 10, hoje + timedelta(days=4), hoje)
    svc.registrar_familia(Familia("FAM-014", "Ana Paula", "***.458.91*-**", "09h-10h"))

    res = svc.confirmar_entrega("FAM-014", lote.id)
    assert res["saldo_restante"] == 9

    with pytest.raises(ValueError, match="Entrega já realizada"):
        svc.confirmar_entrega("FAM-014", lote.id)


def test_integracao_rotas_flask():
    app = create_app()
    client = app.test_client()

    resp_health = client.get("/health")
    assert resp_health.status_code == 200

    resp_estoque = client.get("/api/estoque")
    assert resp_estoque.status_code == 200
    assert len(resp_estoque.get_json()) >= 1
