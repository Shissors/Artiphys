import numpy as np
class ParticleModel:
    """Holds the state of the model"""
    def __init__(self, x, y, vx, vy,radius,mass=1.0):
        self.x = float(x)
        self.y = float(y)
        self.vx = float(vx) #velocity of x
        self.vy = float(vy)
        self.radius =float(radius)
        self.mass = float(mass)
        
    def move(self, dt):
        self.x += self.vx * dt
        self.y += self.vy *dt
    
class CollisionModel:
    """Handles Interactions"""
    def __init__(self, bounds_x, bounds_y):
        self.particles=[]
        self.bounds_x =bounds_x
        self.bounds_y= bounds_y

    def add_particle(self, particle):
        self.particles.append(particle)        
    
    def update(self,dt):
        for p in self.particles:
            p.move(dt)
            self._handle_wall_collision(p)

        self._handle_particle_collisions()
    
    def _handle_wall_collision(self, p):
        if p.x - p.radius <0:
            p.x =p.radius
            p.vx *= -1
        
        elif p.x + p.radius > self.bounds_x:
            p.x = self.bounds_x - p.radius
            p.vx *= -1
        
        if p.y - p.radius < 0:
            p.y = p.radius
            p.vy *= -1

        elif p.y + p.radius > self.bounds_y:
            p.y = self.bounds_y - p.radius
            p.vy *= -1
        
    def _handle_particle_collisions(self):
        n=len(self.particles)

        for i in range (n):
            for j in range(i+1, n):
                p1 = self. particles[i]
                p2 = self.particles[j]

                dx = p2.x -p1.x
                dy = p2.y -p1.y
                distance_sq= dx**2 + dy**2
                min_distance= p1.radius + p2.radius 

                if distance_sq <= min_distance**2:
                    distance =np.sqrt(distance_sq)
                    overlap = min_distance -distance

                    nx= dx/distance
                    ny= dy/distance 

                    p1.x -= nx * overlap /2
                    p1.y -= ny * overlap /2
                    p2.x += nx * overlap /2
                    p2.y += ny * overlap /2

                    dvx = p2.vx- p1.vx
                    dvy = p2.vy -p1.vy

                    v_normal =dvx * nx +dvy * ny

                    if v_normal >0:
                        continue

                    m1 = p1.mass
                    m2 = p2.mass
                    impulse= (2 * v_normal) / (m1+ m2)

                    p1.vx += impulse * m2 * nx
                    p1.vy += impulse * m2 * ny
                    p2.vx -= impulse * m1 * nx
                    p2.vy -= impulse * m1 * ny
                    

