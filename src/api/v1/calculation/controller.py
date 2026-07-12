from decimal import ROUND_HALF_UP, Decimal

from src.api.v1.calculation.schemas import CalculosResponse, DescontosSchema, ProvisoesSchema


class CalculosController:
    SALARIO_MINIMO = Decimal("1621.00")
    TETO_INSS = Decimal("8475.55")
    ALIQUOTA_INSS = Decimal("0.11")
    CUSTO_CONTABILIDADE = Decimal("150.00")

    def __init__(self):
        self.centavos = Decimal("0.01")

    def _arredondar(self, valor: Decimal) -> Decimal:
        """
        Arredonda estritamente para cima a partir do 5.
        Ex: 2.675 vira 2.68 (O padrão esperado pela Receita Federal)
        """
        return valor.quantize(self.centavos, rounding=ROUND_HALF_UP)

    def calculo_pj(self, valor_bruto: float, profissional_ti_eng: bool) -> CalculosResponse:
        regime = "Simples Nacional - Anexo III"
        aliquota = Decimal("0.06")
        bruto_dec = Decimal(str(valor_bruto))

        pro_labore_bruto = (bruto_dec * Decimal("0.28")) if profissional_ti_eng else self.SALARIO_MINIMO
        das = bruto_dec * aliquota

        descontos = self.calcula_descontos(pro_labore_bruto, das)
        valor_liquido = bruto_dec - descontos.total_descontos
        provisoes = self.calcula_provisoes(valor_liquido)

        pro_labore_liquido = pro_labore_bruto - descontos.inss - descontos.irrf
        lucro_total = valor_liquido - pro_labore_liquido
        lucro_disponivel = lucro_total - provisoes.total_provisoes

        return CalculosResponse(
            **{
                "valor_bruto": self._arredondar(bruto_dec),
                "valor_liquido": self._arredondar(valor_liquido),
                "valor_liquido_disponivel": self._arredondar(valor_liquido - provisoes.total_provisoes),
                "pro_labore_bruto": self._arredondar(pro_labore_bruto),
                "pro_labore_liquido": self._arredondar(pro_labore_liquido),
                "lucro_total": self._arredondar(lucro_total),
                "lucro_disponivel": self._arredondar(lucro_disponivel),
                "descontos": descontos,
                "provisoes": provisoes,
                "parametros": {
                    "regime": f"{regime} (Fator R)" if profissional_ti_eng else regime,
                    "das_nominal": f"{int(aliquota * 100)}%",
                    "aliquota_efetiva": f"{self._arredondar((descontos.total_descontos / Decimal(valor_bruto)) * 100)}%",
                    "percentual_pro_labore": f"{self._arredondar((pro_labore_bruto / Decimal(valor_bruto)) * 100)}%",
                },
            }
        )

    def calcula_irrf(self, inss: Decimal, pro_labore_bruto: Decimal) -> Decimal:
        """Calcula o Imposto de Renda Retido na Fonte usando aritmética exata."""
        base_irrf = pro_labore_bruto - inss

        if base_irrf <= Decimal("2259.20"):
            result = Decimal("0.00")
        elif base_irrf <= Decimal("2826.65"):
            result = (base_irrf * Decimal("0.075")) - Decimal("169.44")
        elif base_irrf <= Decimal("3751.05"):
            result = (base_irrf * Decimal("0.15")) - Decimal("381.44")
        elif base_irrf <= Decimal("4664.68"):
            result = (base_irrf * Decimal("0.225")) - Decimal("662.77")
        else:
            result = (base_irrf * Decimal("0.275")) - Decimal("896.00")

        return result

    def calcula_descontos(self, pro_labore_bruto: Decimal, das: Decimal) -> DescontosSchema:
        inss_calculado = pro_labore_bruto * self.ALIQUOTA_INSS
        teto_recolhimento = self.TETO_INSS * self.ALIQUOTA_INSS
        inss_final = min(inss_calculado, teto_recolhimento)

        irrf = self.calcula_irrf(inss=inss_final, pro_labore_bruto=pro_labore_bruto)

        das_arredondado = self._arredondar(das)
        inss_arredondado = self._arredondar(inss_final)
        irrf_arredondado = self._arredondar(irrf)

        total = das_arredondado + inss_arredondado + irrf_arredondado + self.CUSTO_CONTABILIDADE

        return DescontosSchema(
            das=das_arredondado,
            inss=inss_arredondado,
            irrf=irrf_arredondado,
            contabilidade=self.CUSTO_CONTABILIDADE,
            total_descontos=total,
        )

    def calcula_provisoes(self, valor_liquido: Decimal) -> ProvisoesSchema:
        decimo_terceiro = self._arredondar(valor_liquido / 12)
        ferias = self._arredondar((valor_liquido + (valor_liquido / 3)) / 12)
        reserva_emergencia = self._arredondar(valor_liquido * Decimal("0.10"))
        total_provisoes = decimo_terceiro + ferias + reserva_emergencia

        return ProvisoesSchema(
            decimo_terceiro=decimo_terceiro,
            ferias=ferias,
            reserva_emergencia=reserva_emergencia,
            total_provisoes=total_provisoes,
        )
