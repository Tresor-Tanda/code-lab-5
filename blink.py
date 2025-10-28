def translate(angle: float) -> int:
    """
    Convertit un angle en degrés vers l'entrée correspondante
    pour la méthode duty_u16 de la classe servo.
    """

    # Clamp l'angle entre 0 et 180 degrés
    angle = min(max(angle, 0), 180)

    # Étape 1 : calcul de la largeur d'impulsion en microsecondes
    largeur_impulsion = 500 + (angle * 2000 / 180)  # µs

    # Étape 2 : conversion en rapport cyclique (0 à 1)
    cycle = largeur_impulsion / 20000  # période = 20 ms

    # Étape 3 : conversion en valeur PWM entre 0 et 65535
    pwm_value = int(cycle * 65535)

    return pwm_value

