import numpy as np
import rebound
import reboundx

##Units: AU, Solar Masses, Years / 2pi (Gaussian units are standard in Rebound)
##We will use: Length=AU, Mass=Solar Masses, Time=Years/2pi
##Planet 9 Parameters (from Batygin & Brown 2016, Sec 5.2)
P9_MASS_EARTHS = 10.0 ##Mass in Earth masses
P9_A=700.0          ##Semi-major axis (AU) CHANGE TO 700 LATER
P9_E=0.6            ##Eccentricity
P9_INC_DEG=30.0     ##Inclination (degrees)
P9_OMEGA_DEG=150.0  ##Argument of perihelion (degrees)
P9_NODE_DEG=0.0     ##Longitude of ascending node (arbitrary 0)
##Giant Planet Parameters (for J2 calculation), Masses in Solar Masses
M_JUPITER=9.543e-4
M_SATURN=2.857e-4
M_URANUS=4.365e-5
M_NEPTUNE=5.149e-5
##Semi-major axes (AU)
A_JUPITER=5.2
A_SATURN=9.5
A_URANUS=19.2
A_NEPTUNE=30.1
##Simulation Settings
INTEGRATION_TIME = 4e9  ## 4 Billion years (This takes a long time! :s Ayudame diosito)
N_PARTICLES = 320       ## Number of test particles (Sec 5.2 uses 320)