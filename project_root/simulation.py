import rebound
import reboundx
import numpy as np
from project_root import config
from project_root import forces
from project_root import population

def setup_simulation():
    """
    Initializes the Rebound simulation object with the Sun (J2) [Previously
    calculated in forces.py], 
    Neptune, Planet 9, and the test particles.
    """
    sim=rebound.Simulation()
    sim.units=('AU', 'Msun', 'yr2pi')
    ##Sun
    ##Here I am using "hash" as identifier which is Sun
    sim.add(m=1.0, hash="Sun")
    ##Enhanced J2 Moment via REBOUNDx
    ##his simulates the secular gravity of Jupiter, Saturn, and Uranus.
    rebx=reboundx.Extras(sim)
    gh=rebx.load_force("gravitational_harmonics")
    rebx.add_force(gh)
    j2_value, R_ref=forces.calculate_enhanced_j2()
    ##REBOUNDx adds the .params attribute to particles, allowing this to work:
    sim.particles["Sun"].params["J2"]=j2_value
    sim.particles["Sun"].params["R_eq"]=R_ref
    ##The gh force immediately recognizes those specific string names (above), 
    ##grabs the numbers attached to them, and plugs them into the Legendre polynomial P2 (cosθ)​	
    ##to calculate the secular precession on the KBOs.

    ##Neptune (Real Body)
    ##This is the only Gas Giant that is simulated directly
    sim.add(
        m=config.M_NEPTUNE, 
        a=config.A_NEPTUNE, 
        e=0.0086,
        inc=np.radians(1.77),
        hash="Neptune")
    ##Planet 9 (The Perturber) 
    ##I believe is real :s
    sim.add(
        m=config.P9_MASS_EARTHS * 3.003e-6, #Convert Earth Mass to Solar Mass
        a=config.P9_A,
        e=config.P9_E,
        inc=np.radians(config.P9_INC_DEG),
        omega=np.radians(config.P9_OMEGA_DEG),
        Omega=np.radians(config.P9_NODE_DEG),
        hash="Planet9")
    ##Test Particles (The Scattered Disk)
    ##Using the function from populations..py
    sim=population.generate_scattered_disk(sim, num_particles=config.N_PARTICLES)
    ##Configure the Integrator (Mercurius for Hybrid integration)
    ##Here I am using this but this is arbitrary and can be changed
    sim.integrator = "mercurius"
    sim.ri_mercurius.r_crit_hill = 3.0
    sim.dt = 40.0
    ##Move to Center of Momentum frame
    sim.move_to_com()
    return sim