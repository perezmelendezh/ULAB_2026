import numpy as np
from project_root import config

def calculate_enhanced_j2():
    """
    Calculates the J2 moment required to simulate the secular effects
    of Jupiter, Saturn, and Uranus. Based on Eq (5) in Batygin & Brown (2016).
    """
    ##We sum over Jupiter, Saturn, Uranus (Neptune is simulated directly)
    planets = [
        (config.M_JUPITER, config.A_JUPITER),
        (config.M_SATURN, config.A_SATURN),
        (config.M_URANUS, config.A_URANUS)
    ]
    R_ref = config.A_URANUS ##The paper sets physical radius R = a_Uranus
    sum_terms = 0
    for mass, a in planets:
        sum_terms += mass * (a**2)
        
    # Eq 5: J2 = 1/2 * Sum(m_i * a_i^2 / (M_sun * R^2))
    # M_sun is 1.0 in our units
    j2_value = 0.5 * sum_terms / (1.0 * R_ref**2)
    return j2_value, R_ref