import numpy as np
from numpy import random

class PolymerChainModel:
    """Simulates a 2D polymer chain with bond and thermal forces."""

    def __init__(self, num_monomers, stiffness, damping, length=20.0):
        self.num =num_monomers
        self.stiffness=stiffness
        self.damping =damping
        self.rest_length=length

        self.positions =np.zeros((num_monomers, 2))
        self.velocities= np.zeros((num_monomers,2))

        for i in range(num_monomers):
            self.positions[i]=[i * length + 100, 300]
    
    def update(self, dt):
        """Calculates forces and updates all monomer states."""

        forces =np.zeros((self.num, 2))
        for i in range(self.num -1):
            p1= self.positions[i]
            p2= self.positions[i+1]
            v1= self.velocities[i]

            bond_vector=p2-p1
            distance =np.linalg.norm(bond_vector)

            if distance > 1e-6:
                unit_vector = bond_vector / distance
            
            else:
                unit_vector=np.zeros(2)

            displacement= distance -self.rest_length
            F_spring=self.stiffness *displacement *unit_vector

            forces[i] += F_spring
            forces[i+1] -= F_spring

            F_damp= -self.damping +v1
            forces[i] += F_damp
        
        acceleration=forces/1.0

        self.velocities +=acceleration*dt
        self.positions += self.velocities *dt

        anchor_x= self.positions[0,0]
        anchor_y=self.positions[0,1]

        self.velocities[0, :]=0.0
