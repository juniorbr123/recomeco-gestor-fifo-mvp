from datetime import date
from app.models import Lote, Familia


class EstoqueService:
    def __init__(self) -> None:
        self._lotes: list[Lote] = []
        self._familias: list[Familia] = []
        self._seq_lote = 1

    def cadastrar_lote(
        self,
        descricao: str,
        categoria: str,
        quantidade: int,
        validade: date,
        hoje: date | None = None,
    ) -> Lote:
        ref = hoje or date.today()
        if not descricao or not descricao.strip():
            raise ValueError("Descrição do alimento é obrigatória.")
        if quantidade <= 0:
            raise ValueError("Quantidade deve ser maior que zero.")
        if validade < ref:
            raise ValueError("Data inválida: informe uma validade igual ou futura.")

        lote = Lote(
            id=self._seq_lote,
            descricao=descricao.strip(),
            categoria=categoria,
            quantidade=quantidade,
            validade=validade,
        )
        self._seq_lote += 1
        self._lotes.append(lote)
        return lote

    def listar_fifo(self) -> list[Lote]:
        ativos = [l for l in self._lotes if l.quantidade > 0]
        return sorted(ativos, key=lambda l: l.validade)

    def registrar_familia(self, familia: Familia) -> None:
        self._familias.append(familia)

    def listar_familias_por_janela(self, janela: str) -> list[Familia]:
        return [f for f in self._familias if f.janela_horaria == janela]

    def confirmar_entrega(self, codigo_familia: str, lote_id: int) -> dict:
        familia = next((f for f in self._familias if f.codigo == codigo_familia), None)
        if not familia:
            raise ValueError("Família não encontrada.")
        if familia.retirado_ciclo:
            raise ValueError("Entrega já realizada para esta família no ciclo atual.")

        lote = next((l for l in self._lotes if l.id == lote_id), None)
        if not lote or lote.quantidade <= 0:
            raise ValueError("Lote indisponível ou sem saldo suficiente.")

        lote.quantidade -= 1
        familia.retirado_ciclo = True
        return {
            "familia": familia.codigo,
            "lote_id": lote.id,
            "saldo_restante": lote.quantidade,
        }
