from fastapi import APIRouter, Depends, Query

from src.api.common.dependencies import get_decoded_token
from src.api.v1.calculos.controller import CalculosController, CalculosResponse

router = APIRouter()


@router.get("/", response_model=CalculosResponse)
async def root(
    valor_bruto: float = Query(ge=2000, title="Valor Bruto", description="Valor total bruto a ser calculado"),
    profissional_ti_eng: bool = Query(
        False, title="Profissional TI, Engenharia e afins", description="Se sua empresa é de TI, engenharia e afins"
    ),
    controller: CalculosController = Depends(CalculosController),
    _=Depends(get_decoded_token),
):
    return controller.calculo_pj(valor_bruto, profissional_ti_eng)
