"""
This module implements a particle system for complex animcation effects.  For more details, see
http://asciimatics.readthedocs.io/en/latest/animation.html
"""

from abc import ABCMeta, abstractmethod
from copy import copy
from math import pi, sin, cos, sqrt
from typing import Callable, List, Optional, Tuple, Union, cast
from random import uniform, randint
from asciimatics.effects import Effect
from asciimatics.screen import Screen


class Particle():
    """
    A single particle in a Particle Effect.
    """

    def __init__(self,
                 chars: str,
                 x: float,
                 y: float,
                 dx: float,
                 dy: float,
                 colours: List[Tuple[Optional[int], Optional[int], Optional[int]]],
                 life_time: int,
                 move: Callable,
                 next_colour: Optional[Callable] = None,
                 next_char: None = None,
                 parm: Optional[float] = None,
                 on_create: Optional[Callable] = None,
                 on_each: Optional[Callable] = None,
                 on_destroy: Optional[Callable] = None):
        """
        :param chars: String of characters to use for the particle.
        :param x: The initial horizontal position of the particle.
        :param y: The initial vertical position of the particle.
        :param dx: The initial horizontal velocity of the particle.
        :param dy: The initial vertical velocity of the particle.
        :param colours: A list of colour tuples to use for the particle.
        :param life_time: The life time of the particle.
        :param move: A function which returns the next location of the particle.
        :param next_colour: An optional function to return the next colour for
            the particle.  Defaults to a linear progression of `chars`.
        :param next_char: An optional function to return the next character for
            the particle.  Defaults to a linear progression of `colours`.
        :param parm: An optional parameter for use within any of the
        :param on_create: An optional function to spawn new particles when this
            particle first is created.
        :param on_each: An optional function to spawn new particles for every
            frame of this particle (other than creation/destruction).
        :param on_destroy: An optional function to spawn new particles when this
            particle is destroyed.
        """
        self.chars = chars
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.colours = colours
        self.time = 0
        self.life_time = life_time

        self._move = move
        self._next_colour = (self._default_next_colour if next_colour is None else next_colour)
        self._next_char = (self._default_next_char if next_char is None else next_char)
        self._last: Optional[tuple[str, int, int, Optional[int], Optional[int], Optional[int]]] = None
        self.parm = parm
        self._on_create = on_create
        self._on_each = on_each
        self._on_destroy = on_destroy

    @staticmethod
    def _default_next_char(particle: "Particle") -> str:
        """
        Default next character implementation - linear progression through
        each character.
        """
        pass

    @staticmethod
    def _default_next_colour(particle: "Particle") -> Tuple[Optional[int], Optional[int], Optional[int]]:
        """
        Default next colour implementation - linear progression through
        each colour tuple.
        """
        pass

    def last(self) -> Optional[Tuple[str, int, int, Optional[int], Optional[int], Optional[int]]]:
        """
        The last attributes returned for this particle - typically used for
        clearing out the particle on the next frame.  See :py:meth:`.next` for
        details of the returned results.
        """
        pass

    def next(self) -> Tuple[str, int, int, Optional[int], Optional[int], Optional[int]]:
        """
        The set of attributes for this particle for the next frame to be
        rendered.

        :returns: A tuple of (character, x, y, fg, attribute, bg)
        """
        pass


class ParticleEmitter():
    """
    An emitter for a particle system to create a set of :py:obj:`._Particle`
    objects for a :py:obj:`.ParticleEffect`.  After initialization, the
    emitter will be called once per frame to be displayed on the Screen.
    """

    def __init__(self,
                 screen: Screen,
                 x: Union[float, int],
                 y: Union[float, int],
                 count: int,
                 new_particle: Callable,
                 spawn: int,
                 life_time: int,
                 blend: bool = False):
        """
        :param screen: The screen to which the particle system will be rendered.
        :param x: The x location of origin of the particle system.
        :param y: The y location of origin of the particle system.
        :param count: The count of new particles to spawn on each frame.
        :param new_particle: The function to call to spawn a new particle.
        :param spawn: The number of frames for which to spawn particles.
        :param life_time: The life time of the whole particle system.
        :param blend: Whether to blend particles or not.  A blended system
            picks the colour based on the number of overlapping particles,
            while an unblended one picks the colour based on a the state of
            Each Particle individually as they are drawn.
            Defaults to False.
        """
        super().__init__()
        self._screen = screen
        self._x = x
        self._y = y
        self._count = count
        self._new_particle = new_particle
        self._life_time = life_time
        self.particles: list[Particle] = []
        self.time_left = spawn
        self._blend = blend

    @staticmethod
    def _find_colour(particle: Particle,
                     start_index: int,
                     screen_data: Tuple[int, Optional[int], Optional[int], Optional[int]]) -> int:
        """
        Helper function to find an existing colour in the particle palette.
        """
        pass

    def update(self):
        """
        The function to draw a new frame for the particle system.
        """
        pass


class ParticleEffect(Effect, metaclass=ABCMeta):
    """
    An Effect that uses a :py:obj:`.ParticleEmitter` to create the animation.

    To define a new ParticleEffect, you must implement the reset() method to
    construct a chain of ParticleEmitter objects and append them to the internal
    _active_systems list.
    """

    def __init__(self, screen: Screen, x: int, y: int, life_time: int, **kwargs):
        """
        :param screen: The Screen being used for the Scene.
        :param x: The column (x coordinate) for the origin of the effect.
        :param y: The line (y coordinate) for the origin of the effect.
        :param life_time: The life time of the effect.

        Also see the common keyword arguments in :py:obj:`.Effect`.
        """
        super().__init__(screen, **kwargs)
        self._x = x
        self._y = y
        self._life_time = life_time
        self._active_systems: list[ParticleEmitter] = []
        self.reset()

    @abstractmethod
    def reset(self):
        """
        Reset the particle effect back to its initial state.  This must be
        implemented by the child classes.
        """




class Rocket(ParticleEmitter):
    """
    A rocket being launched from the ground.
    """

    def __init__(self, screen: Screen, x: int, y: int, life_time: int, on_destroy: Optional[Callable] = None):
        """
        :param screen: The Screen being used for this particle system.
        :param x: The column (x coordinate) for the origin of the rocket.
        :param y: The line (y coordinate) for the origin of the rocket.
        :param life_time: The life time of the rocket.
        :param on_destroy: The function to call when the rocket explodes.
        """
        super().__init__(screen, x, screen.height - 1, 1, self._next_particle, 1, life_time)
        self._end_y = y
        self._acceleration = (self._end_y - self._y) // life_time
        self._on_destroy = on_destroy




class RingExplosion(ParticleEmitter):
    """
    A classic firework explosion in a simple ring.
    """

    def __init__(self, screen: Screen, x: int, y: int, life_time: int):
        """
        :param screen: The Screen being used for this particle system.
        :param x: The column (x coordinate) for the origin of this explosion.
        :param y: The line (y coordinate) for the origin of this explosion.
        :param life_time: The life time of this explosion.
        """
        super().__init__(screen, x, y, 30, self._next_particle, 1, life_time)
        self._colour = randint(1, 7)
        self._acceleration = 1.0 - (1.0 / life_time)




class SerpentExplosion(ParticleEmitter):
    """
    A firework explosion where each trail changes direction.
    """

    def __init__(self, screen: Screen, x: int, y: int, life_time: int):
        """
        :param screen: The Screen being used for this particle system.
        :param x: The column (x coordinate) for the origin of this explosion.
        :param y: The line (y coordinate) for the origin of this explosion.
        :param life_time: The life time of this explosion.
        """
        super().__init__(screen, x, y, 8, self._next_particle, 2, life_time)
        self._colour = randint(1, 7)




class StarExplosion(ParticleEmitter):
    """
    A classic firework explosion to a Peony shape with trails.
    """

    def __init__(self, screen: Screen, x: int, y: int, life_time: int, points: int, on_each: Callable):
        """
        :param screen: The Screen being used for this particle system.
        :param x: The column (x coordinate) for the origin of this explosion.
        :param y: The line (y coordinate) for the origin of this explosion.
        :param life_time: The life time of this explosion.
        :param points: Number of points the explosion should have.
        :param on_each: The function to call to spawn a trail.
        """
        super().__init__(screen, x, y, points, self._next_particle, 1, life_time)
        self._colour = randint(1, 7)
        self._acceleration = 1.0 - (1.0 / life_time)
        self._on_each = on_each
        self._points = points
        self._point_count = 0




class StarTrail(ParticleEmitter):
    """
    A trail for a :py:obj:`.StarExplosion`.
    """

    def __init__(self, screen: Screen, x: float, y: float, life_time: int, colour: Optional[int]):
        """
        :param screen: The Screen being used for this particle system.
        :param x: The column (x coordinate) for the origin of this trail.
        :param y: The line (y coordinate) for the origin of this trail.
        :param life_time: The life time of this trail.
        :param colour: The colour of this trail.
        """
        super().__init__(screen, x, y, 1, self._next_particle, 1, life_time)
        self._colour = colour




class PalmExplosion(ParticleEmitter):
    """
    A classic firework explosion into a palm shape.
    """

    def __init__(self, screen: Screen, x: int, y: int, life_time: int, on_each: Optional[Callable] = None):
        """
        :param screen: The Screen being used for this particle system.
        :param x: The column (x coordinate) for the origin of this explosion.
        :param y: The line (y coordinate) for the origin of this explosion.
        :param life_time: The life time of this explosion.
        :param on_each: The function to call to spawn a trail.
        """
        super().__init__(screen, x, y, 6, self._next_particle, 2, life_time)
        self._colour = randint(1, 7)
        self._on_each = on_each
        self._arc_start = uniform(pi / 6, pi / 3)
        self._arc_end = self._arc_start + uniform(pi / 6, pi / 2)




class ExplosionFlames(ParticleEmitter):
    """
    An explosion of flame and smoke.
    """

    def __init__(self, screen: Screen, x: int, y: int, life_time: int):
        """
        :param screen: The Screen being used for this particle system.
        :param x: The column (x coordinate) for the origin of this explosion.
        :param y: The line (y coordinate) for the origin of this explosion.
        :param life_time: The life time of this explosion.
        """
        super().__init__(screen, x, y, 30, self._next_particle, life_time - 10, life_time, blend=True)





class DropEmitter(ParticleEmitter):
    """
    Replicate the whole screen with Particles and then drop them a cell at a
    time.
    """

    def __init__(self, screen: Screen, life_time: int):
        """
        :param screen: The Screen being used for this particle system.
        :param life_time: The life time of this particle system.
        """
        super().__init__(screen, 0, 0, 20, self._next_particle, life_time, life_time)
        self._particles: Optional[list[tuple[int, int, int, Optional[int], Optional[int],
                                             Optional[int]]]] = None
        self._full_count = 0




class ShotEmitter(ParticleEmitter):
    """
    Replicate the whole screen with Particles and then explode the screen from
    a given location.
    """

    def __init__(self, screen: Screen, x: int, y: int, diameter: Optional[int], life_time: int):
        """
        :param screen: The Screen being used for this particle system.
        :param x: The x position of the origin of the explosion.
        :param y: The y position of the origin of the explosion.
        :param diameter: The diameter of the explosion.
        :param life_time: The life time of this particle system.
        """
        super().__init__(screen, x, y, 50, self._next_particle, life_time, life_time)
        self._particles: Optional[list[tuple[int, int, int, Optional[int], Optional[int],
                                             Optional[int]]]] = None
        self._diameter = diameter






class RainSource(ParticleEmitter):
    """
    Source of the raindrops for a rain storm effect.  This emits rain drops
    from a single line at the top of the screen (starting sufficiently off-
    screen to ensure that it can cover all the screen due to horizontal motion).
    """

    def __init__(self, screen: Screen, life_time: int, on_each: Callable):
        """
        :param screen: The Screen being used for this particle system.
        :param life_time: The life time of this particle system.
        :param on_each: Function to call on each iteration of the particle.
        """
        super().__init__(screen, 0, 0, 4, self._next_particle, life_time, life_time)
        self._particles = None
        self._on_each = on_each




class Splash(ParticleEmitter):
    """
    Splash effect for falling rain.
    """

    def __init__(self, screen: Screen, x: int, y: int):
        """
        :param screen: The Screen being used for this particle system.
        """
        super().__init__(screen, x, y, 1, self._next_particle, 1, 3)




class _BaseFirework(ParticleEffect, metaclass=ABCMeta):
    """
    Base class for fireworks, to handle common Rocket logic.
    """


    @abstractmethod
    def _next(self, parent):
        """
        Next particle effect after the rocket.
        """


class StarFirework(_BaseFirework):
    """
    Classic rocket with star explosion.
    """




class RingFirework(_BaseFirework):
    """
    Classic rocket with ring explosion.
    """



class SerpentFirework(_BaseFirework):
    """
    A firework where each trail changes direction.
    """



class PalmFirework(_BaseFirework):
    """
    Classic palm shaped firework.
    """




class Explosion(ParticleEffect):
    """
    An explosion effect.
    """



class DropScreen(ParticleEffect):
    """
    Drop all the text on the screen as if it was subject to gravity.
    """

    def __init__(self, screen: Screen, life_time: int, **kwargs):
        """
        See :py:obj:`.ParticleEffect` for details of the parameters.
        """
        # No need for an origin as this uses the whole screen.
        super().__init__(screen, 0, 0, life_time, **kwargs)



class ShootScreen(ParticleEffect):
    """
    Shoot the screen out like a massive gunshot.
    """

    def __init__(self,
                 screen: Screen,
                 x: int,
                 y: int,
                 life_time: int,
                 diameter: Optional[int] = None,
                 **kwargs):
        """
        See :py:obj:`.ParticleEffect` for details of the parameters.

        In addition, it is possible to set the diameter of this effect using the extra keyword parameter.
        """
        # Need to set the field first because the underlying constructor calls reset.
        self._diameter = diameter
        super().__init__(screen, x, y, life_time, **kwargs)



class Rain(ParticleEffect):
    """
    Rain storm effect.
    """

    def __init__(self, screen: Screen, life_time: int, **kwargs):
        """
        See :py:obj:`.ParticleEffect` for details of the parameters.
        """
        # No need for an origin as this uses the whole screen.
        super().__init__(screen, 0, 0, life_time, **kwargs)


