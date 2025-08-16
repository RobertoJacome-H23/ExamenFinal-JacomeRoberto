from typing import List, Dict, Tuple

def optimize_knapsack(capacidad: int, items: List[Dict]) -> Tuple[List[str], int, int]:
    """
    Resuelve el 0/1 knapsack por Programación Dinámica (O(n * capacidad)).
    Devuelve (lista_nombres_seleccionados, ganancia_total, peso_total).
    items: [{"nombre": str, "peso": int, "ganancia": int}, ...]
    """
    n = len(items)
    if capacidad < 0:
        return [], 0, 0
   
    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]
    keep = [[False] * (capacidad + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wt = int(items[i - 1]["peso"])
        val = int(items[i - 1]["ganancia"])
        for w in range(0, capacidad + 1):
           
            dp[i][w] = dp[i - 1][w]
           
            if wt <= w and dp[i - 1][w - wt] + val > dp[i][w]:
                dp[i][w] = dp[i - 1][w - wt] + val
                keep[i][w] = True

   
    w = capacidad
    seleccionados = []
    peso_total = 0
    for i in range(n, 0, -1):
        if keep[i][w]:
            seleccionados.insert(0, items[i - 1]["nombre"])
            peso_total += int(items[i - 1]["peso"])
            w -= int(items[i - 1]["peso"])  
    ganancia_total = dp[n][capacidad]
    return seleccionados, ganancia_total, peso_total
