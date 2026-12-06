import math
import array
import random
import pygame


class soundeff:
    def __init__(self):
        self.enabled = True
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=44100, size=-16, channels=1, buffer=512)
            self.thud_sound = self._make_thud(freq=95, duration=0.14)
            self.click_sound = self._make_beep(freq=520, duration=0.05)
            self.reset_sound = self._make_beep(freq=340, duration=0.07)
            self.wind_sound = self._make_wind(duration=0.25)
        except pygame.error:
            self.enabled = False

    def _make_thud(self, freq=95, duration=0.14):
        """Synthesizes a punchy decaying bass thud for ground impacts."""
        sample_rate = 44100
        n_samples = int(sample_rate * duration)
        buf = array.array("h")
        for i in range(n_samples):
            t = i / sample_rate
            inst_freq = freq * math.exp(-t * 14.0)
            envelope = math.exp(-t * 22.0)
            sample = int(28000 * envelope * math.sin(2.0 * math.pi * inst_freq * t))
            buf.append(max(-32767, min(32767, sample)))
        return pygame.mixer.Sound(buffer=buf)

    def _make_beep(self, freq=520, duration=0.05):
        """Synthesizes a crisp UI release/reset click."""
        sample_rate = 44100
        n_samples = int(sample_rate * duration)
        buf = array.array("h")
        for i in range(n_samples):
            t = i / sample_rate
            envelope = math.exp(-t * 35.0)
            sample = int(14000 * envelope * math.sin(2.0 * math.pi * freq * t))
            buf.append(max(-32767, min(32767, sample)))
        return pygame.mixer.Sound(buffer=buf)

    def _make_wind(self, duration=0.25):
        """Synthesizes a soft aerodynamic air-rush burst."""
        sample_rate = 44100
        n_samples = int(sample_rate * duration)
        buf = array.array("h")
        prev = 0.0
        for i in range(n_samples):
            t = i / sample_rate
            envelope = math.sin(math.pi * (t / duration))
            white = random.uniform(-1.0, 1.0)
            filtered = 0.85 * prev + 0.15 * white
            prev = filtered
            sample = int(16000 * envelope * filtered)
            buf.append(max(-32767, min(32767, sample)))
        return pygame.mixer.Sound(buffer=buf)

    def play_bounce(self, impact_speed):
        """Plays a ground impact thud scaled to the object's landing velocity."""
        if not self.enabled or impact_speed < 35.0:
            return
        vol = min(1.0, impact_speed / 650.0)
        self.thud_sound.set_volume(vol)
        self.thud_sound.play()

    def play_release(self):
        if self.enabled:
            self.click_sound.play()

    def play_reset(self):
        if self.enabled:
            self.reset_sound.play()

    def play_drag_rush(self, drag_acc):
        """Plays subtle air rush when aerodynamic drag is strong."""
        if not self.enabled:
            return
        if abs(drag_acc) > 15.0 and not pygame.mixer.get_busy():
            vol = min(0.45, abs(drag_acc) / 180.0)
            self.wind_sound.set_volume(vol)
            self.wind_sound.play()