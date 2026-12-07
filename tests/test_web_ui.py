from app import create_app


def test_renderizacao_telas_acessiveis_e_fluxo_web():
    app = create_app()
    client = app.test_client()

    r1 = client.get("/")
    assert r1.status_code == 200
    assert b"Estoque Priorit" in r1.data

    r2 = client.get("/operacao")
    assert r2.status_code == 200
    assert b"FAM-014" in r2.data

    r3 = client.get("/resultados")
    assert r3.status_code == 200
    assert b"Resumo Operacional" in r3.data
