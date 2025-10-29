from classes.particle.particle import Particle

# https://www.makeuseof.com/pygame-games-special-effects-particle-systems-visual-enhancements/
class ParticleSystem:
    def __init__(self, game_manager):
        self.particles = []
        self.game_manager = game_manager

    def add_particle(self, x, y, spread):
        self.particles.append(Particle(x, y, spread))

    def update(self):
        self.add_racer_particles()

        for particle in self.particles:
            particle.update()

            if particle.lifetime <= 0:
                self.particles.remove(particle)

    def draw(self, window, render_pos_x):
        for particle in self.particles:
            particle.draw(window, render_pos_x)

    def add_racer_particles(self):
        for racer in self.game_manager.all_racers:
            if racer.velocity[0] > 0:
                particle_y = racer.rect.y + racer.sprite_height / 2
                particle_x = racer.rect.x
                self.add_particle(particle_x, particle_y, racer.velocity[0] // 2)