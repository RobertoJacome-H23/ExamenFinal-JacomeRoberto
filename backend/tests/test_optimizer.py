from backend.app.optimizer import optimize_knapsack

def test_case_exito_1():
    capacidad = 10000
    objetos = [
        {"nombre": "Fondo_A", "peso": 2000, "ganancia": 1500},
        {"nombre": "Fondo_B", "peso": 4000, "ganancia": 3500},
        {"nombre": "Fondo_C", "peso": 5000, "ganancia": 4000},
        {"nombre": "Fondo_D", "peso": 3000, "ganancia": 2500},
        {"nombre": "Fondo_E", "peso": 1500, "ganancia": 1800},
    ]
    sel, gan, pes = optimize_knapsack(capacidad, objetos)
    assert set(sel) == set(["Fondo_B", "Fondo_C", "Fondo_E"])
    assert gan == 9300
    assert pes == 10000

def test_case_exito_2():
    capacidad = 8000
    objetos = [
        {"nombre": "Acción_X", "peso": 1000, "ganancia": 800},
        {"nombre": "Acción_Y", "peso": 2500, "ganancia": 2200},
        {"nombre": "Acción_Z", "peso": 3000, "ganancia": 2800},
        {"nombre": "Bono_P", "peso": 4000, "ganancia": 3000},
        {"nombre": "Bono_Q", "peso": 1500, "ganancia": 1200},
    ]
    sel, gan, pes = optimize_knapsack(capacidad, objetos)
    assert set(sel) == set(["Acción_Y", "Acción_Z", "Bono_Q"])
    assert gan == 6200
    assert pes == 7000

def test_case_exito_3():
    capacidad = 5000
    objetos = [
        {"nombre": "Cripto_1", "peso": 500, "ganancia": 700},
        {"nombre": "Cripto_2", "peso": 800, "ganancia": 1000},
        {"nombre": "ETF_1", "peso": 1500, "ganancia": 1300},
        {"nombre": "ETF_2", "peso": 2000, "ganancia": 1800},
        {"nombre": "NFT_Alpha", "peso": 3000, "ganancia": 2500},
    ]
    sel, gan, pes = optimize_knapsack(capacidad, objetos)
    assert set(sel) == set(["Cripto_1", "Cripto_2", "ETF_2", "ETF_1"])
    assert gan == 4800
    assert pes == 5000

def test_capacidad_cero():
    capacidad = 0
    objetos = [
        {"nombre": "A", "peso": 1, "ganancia": 100},
    ]
    sel, gan, pes = optimize_knapsack(capacidad, objetos)
    assert sel == []
    assert gan == 0
    assert pes == 0

def test_peso_cero():
   
    capacidad = 5
    objetos = [
        {"nombre": "Gratis", "peso": 0, "ganancia": 10},
        {"nombre": "Normal", "peso": 5, "ganancia": 5},
    ]
    sel, gan, pes = optimize_knapsack(capacidad, objetos)
    assert "Gratis" in sel
    assert gan >= 10
    assert pes <= 5
