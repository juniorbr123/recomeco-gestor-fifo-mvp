from app import create_app


def test_renderizacao_telas_acessiveis_e_fluxo_web():
    app = create_app()
    client = app.test_client()

    r1 = client.get("/")
    assert r1.status_code == 200
    assert b"Estoque Priorit" in r1.data

    r2 = client.get("/operacao?janela=09h-10h")
    assert r2.status_code == 200
    assert b"FAM-014" in r2.data

    r2_segunda_janela = client.get("/operacao?janela=10h-11h")
    assert r2_segunda_janela.status_code == 200
    assert b"FAM-021" in r2_segunda_janela.data

    r3 = client.get("/resultados")
    assert r3.status_code == 200
    assert b"Resumo Operacional" in r3.data
