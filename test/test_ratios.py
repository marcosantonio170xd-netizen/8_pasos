import pytest
from motor.ratios import calcular_per

#verifica que un calculo normal de el resultado correcto
def test_calcular_per_normal():
    assert calcular_per(100, 5) == 20.0
    assert calcular_per(520, 20) == 26.0

#Verifica que el sistema lance ValueError si el beneficio es 0 o negativo
def test_calcular_per_error_beneficio():
    with pytest.raises(ValueError):
        calcular_per(100, 0)
    with pytest.raises(ValueError):
        calcular_per(100, -10)