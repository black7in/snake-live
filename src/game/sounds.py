import math
import struct
import pygame

_RATE = 44100


def _build_sound(segments, wave="square"):
    """
    segments: lista de (freq_start, freq_end, volume, duration_s)
    Genera un buffer PCM 16-bit mono y lo devuelve como pygame.mixer.Sound.
    """
    total = sum(int(d * _RATE) for *_, d in segments)
    buf   = bytearray(total * 2)
    pos   = 0

    for freq0, freq1, vol, dur in segments:
        n     = int(dur * _RATE)
        phase = 0.0
        for i in range(n):
            freq   = freq0 + (freq1 - freq0) * (i / max(n - 1, 1))
            phase += 2 * math.pi * freq / _RATE
            raw    = (1.0 if math.sin(phase) >= 0 else -1.0) if wave == "square" else math.sin(phase)
            val    = max(-32768, min(32767, int(raw * 32767 * vol)))
            struct.pack_into("<h", buf, (pos + i) * 2, val)
        pos += n

    return pygame.mixer.Sound(buffer=bytes(buf))


class Sounds:
    def __init__(self):
        self.enabled   = False
        self._rose     = None
        self._heart    = None
        self._apple    = None
        self._gameover = None

    def load(self):
        return  # MUTED
        try:
            pygame.mixer.init(_RATE, -16, 1, 512)
            # Rose: bloop doble (pickup clásico)
            self._rose     = _build_sound([(523, 523, 0.35, 0.05), (659, 659, 0.35, 0.07)])
            # Heart: barrido descendente (shrink)
            self._heart    = _build_sound([(700, 180, 0.40, 0.22)])
            # Apple: chirp ascendente (speed up)
            self._apple    = _build_sound([(300, 900, 0.40, 0.15)])
            # Game over: tres notas descendentes
            self._gameover = _build_sound(
                [(440, 440, 0.4, 0.12), (370, 370, 0.4, 0.12), (277, 277, 0.4, 0.30)],
                wave="sine",
            )
            self.enabled = True
        except Exception:
            self.enabled = False  # sin audio → silencioso, no rompe el juego

    def play_eat(self, food_type):
        if not self.enabled:
            return
        from .food import FoodType
        match food_type:
            case FoodType.ROSE:  self._rose  and self._rose.play()
            case FoodType.HEART: self._heart and self._heart.play()
            case FoodType.APPLE: self._apple and self._apple.play()

    def play_game_over(self):
        if self.enabled and self._gameover:
            self._gameover.play()
