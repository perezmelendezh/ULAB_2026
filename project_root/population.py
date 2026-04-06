import numpy as np
import rebound
from project_root import config

def generate_scattered_disk(sim, num_particles=config.N_PARTICLES):
    """
    Adds test particles to the rebound simulation instance.
    Follows distribution from Section 5.2. of 2016 paper lol
    """
    ##Pre-calculate Planet 9's longitude of perihelion (varpi)
    ##\varpi = omega + Omega. 
    p9_varpi=np.radians(config.P9_OMEGA_DEG + config.P9_NODE_DEG)
    ##Target anti-alignment (180 degrees away)
    target_varpi=p9_varpi + np.pi
    
    for _ in range(num_particles):
        ##Semi-major axis: 150 to 550 AU
        a=np.random.uniform(150, 550)
        ## Perihelion distance: 30 to 50 AU
        q=np.random.uniform(30, 50)
        ##Calculate eccentricity from a and q (q = a(1-e) -> e = 1 - q/a)
        e=1 - (q / a)
        ##Inclination: Half-normal with sigma = 15 degrees
        inc_deg=np.abs(np.random.normal(0, 15))
        inc= np.radians(inc_deg)
        ##Longitude of Ascending Node: Uniform
        Omega=np.random.uniform(0, 2*np.pi)
        ##Argument of Perihelion (omega)
        ##We want varpi = omega + Omega to be target_varpi
        ##So omega = target_varpi - Omega
        omega=target_varpi - Omega
        ##Mean Anomaly: Random
        ##Here we want Mean Anomaly to distribuite it 
        ##Around the whole disk
        M=np.random.uniform(0, 2*np.pi)
        sim.add(a=a, e=e, inc=inc, Omega=Omega, omega=omega, M=M)
    return sim