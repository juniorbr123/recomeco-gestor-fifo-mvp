from dataclasses import dataclass
from datetime import date


@dataclass
class Lote:
    id: int
    descricao: str
    categoria: str  # "perecivel" ou "nao_perecivel"
    quantidade: int
    validade: date

    def dias_para_vencer(self, referencia: date | None = None) -> int:
        ref = referencia or date.today()
        return (self.validade - ref).days

    def nivel_prioridade(self, referencia: date | None = None) -> str:
        dias = self.dias_para_vencer(referencia)
        if dias <= 5:
            return "URGENTE"
        if dias <= 15:
            return "ATENCAO"
        return "REGULAR"


@dataclass
class Familia:
    codigo: str          # Ex.: FAM-014
    responsavel: str
    cpf_parcial: str     # Minimização LGPD (RNF02): ***.458.91*-**
    janela_horaria: str  # Ex.: "09h-10h"
    retirado_ciclo: bool = False
