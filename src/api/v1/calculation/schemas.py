from decimal import Decimal

from pydantic import BaseModel


class DescontosSchema(BaseModel):
    das: Decimal = Decimal("600.00")
    inss: Decimal = Decimal("308.00")
    irrf: Decimal = Decimal("17.46")
    contabilidade: Decimal = Decimal("150.00")
    total_descontos: Decimal = Decimal("1075.46")


class ProvisoesSchema(BaseModel):
    decimo_terceiro: Decimal = Decimal("743.71")
    ferias: Decimal = Decimal("991.62")
    reserva_emergencia: Decimal = Decimal("892.45")
    total_provisoes: Decimal = Decimal("2627.78")


class ParametrosSchema(BaseModel):
    regime: str = "Simples Nacional - Anexo III"
    das_nominal: str = "6%"
    aliquota_efetiva: str = "10.00%"
    percentual_pro_labore: str = "28.00%"


class CalculosResponse(BaseModel):
    valor_bruto: Decimal = Decimal("10000")
    valor_liquido: Decimal = Decimal("8924.54")
    valor_liquido_disponivel: Decimal = Decimal("6296.76")
    pro_labore_bruto: Decimal = Decimal("2800.00")
    pro_labore_liquido: Decimal = Decimal("2800.00")
    lucro_total: Decimal = Decimal("7629.00")
    lucro_disponivel: Decimal = Decimal("10000")
    descontos: DescontosSchema
    provisoes: ProvisoesSchema
    parametros: ParametrosSchema
