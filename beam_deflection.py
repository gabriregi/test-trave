"""
Freccia massima di una trave a sbalzo con carico concentrato all'estremità.
Formula: delta = F * L^3 / (3 * E * I)
Unità SI: F [N], L [m], E [Pa], I [m^4] -> delta [m]
"""


def calculate_beam_deflection(F: float, L: float, E: float, I: float) -> float:
    """Calcola la freccia massima (delta) di una trave a sbalzo con carico all'estremità."""
    if F <= 0:
        raise ValueError("F (forza) deve essere positivo [N]")
    if L <= 0:
        raise ValueError("L (lunghezza) deve essere positivo [m]")
    if E <= 0:
        raise ValueError("E (modulo di Young) deve essere positivo [Pa]")
    if I <= 0:
        raise ValueError("I (momento d'inerzia) deve essere positivo [m^4]")

    delta = F * L**3 / (3 * E * I)
    return delta


def test_calculate_beam_deflection():
    """Test con valori che danno risultato esatto verificabile a mano."""
    # Caso 1: risultato esatto = 2.0
    # Scelgo F=6, L=2, E=8, I=1 → δ = 6·2³/(3·8·1) = 48/24 = 2.0 (esatto)
    F, L, E, I = 6.0, 2.0, 8.0, 1.0
    delta = calculate_beam_deflection(F, L, E, I)
    expected = 2.0

    print("=" * 50)
    print("  Trave a sbalzo - carico concentrato all'estremità")
    print("=" * 50)
    print(f"  Forza (F)         : {F:>.1f} N")
    print(f"  Lunghezza (L)     : {L:>.1f} m")
    print(f"  Modulo di Young   : {E:>.1f} Pa")
    print(f"  Momento d'inerzia : {I:>.1f} m^4")
    print("-" * 50)
    print(f"  Freccia massima   : {delta:.6f} m = {delta * 1000:.3f} mm")
    print("-" * 50)

    assert abs(delta - expected) < 1e-12, f"Errore: atteso {expected}, ottenuto {delta}"
    print(f"  [OK] delta = {delta:.6f} == {expected:.6f} (controllo a mano: 6*8/(3*8*1) = 2.0)")
    print("=" * 50)

    # Caso 2: risultato esatto = 1.0
    # Scelgo F=3, L=1, E=1, I=1 -> delta = 3*1^3/(3*1*1) = 3/3 = 1.0 (esatto)
    F2, L2, E2, I2 = 3.0, 1.0, 1.0, 1.0
    delta2 = calculate_beam_deflection(F2, L2, E2, I2)
    expected2 = 1.0

    print("  Test 2 (risultato esatto): delta = 3*1^3/(3*1*1) = 1.0")
    assert abs(delta2 - expected2) < 1e-12, f"Errore: atteso {expected2}, ottenuto {delta2}"
    print(f"  [OK] delta = {delta2:.6f} == {expected2:.6f}")
    print("=" * 50)

    # Test validazione input negativo
    try:
        calculate_beam_deflection(-100, 2.0, 200e9, 8.356e-6)
        assert False, "Dovrebbe alzare ValueError"
    except ValueError as e:
        print(f"  [OK] Validazione corretta: {e}")

    print("=" * 50)
    print("  Tutti i test passati!")
    print("=" * 50)


if __name__ == "__main__":
    test_calculate_beam_deflection()
