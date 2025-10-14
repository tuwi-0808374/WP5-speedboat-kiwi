from classes.particle import Particle

# https://www.makeuseof.com/pygame-games-special-effects-particle-systems-visual-enhancements/
class ParticleSystem:
    def __init__(self):
        self.particles = []

    def add_particle(self, x, y, spread):
        self.particles.append(Particle(x, y, spread))

    def update(self):
        for particle in self.particles:
            particle.update()

            if particle.lifetime <= 0:
                self.particles.remove(particle)

    def draw(self, window, render_pos_x):
        for particle in self.particles:
            particle.draw(window, render_pos_x)