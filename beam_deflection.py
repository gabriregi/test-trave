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
    """Test con valori noti: calcola e verifica."""
    # Valori di test
    F = 1000.0      # N
    L = 2.0          # m
    E = 200e9        # Pa (acciaio)
    I = 8.356e-6     # m^4 (es. HEA 200)

    delta = calculate_beam_deflection(F, L, E, I)

    # Valore atteso: 1000 * 8 / (3 * 200e9 * 8.356e-6) = 8000 / 5013600 = 0.00159569 m
    expected = 1.596e-3  # circa 1.596 mm
    tolerance = 1e-5

    print("=" * 50)
    print("  Trave a sbalzo - carico concentrato all'estremità")
    print("=" * 50)
    print(f"  Forza (F)         : {F:>.1f} N")
    print(f"  Lunghezza (L)     : {L:>.1f} m")
    print(f"  Modulo di Young   : {E:>.3e} Pa")
    print(f"  Momento d'inerzia : {I:>.3e} m^4")
    print("-" * 50)
    print(f"  Freccia massima   : {delta:.6f} m = {delta * 1000:.3f} mm")
    print("-" * 50)

    assert abs(delta - expected) < tolerance, f"Errore: atteso {expected:.6f}, ottenuto {delta:.6f}"
    print(f"  [OK] Valore corrispondente (atteso ~= {expected*1000:.3f} mm)")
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
