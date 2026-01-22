from manim import *
from manim_slides import Slide

class Intro(Slide):
    def construct(self):
        title = Tex("Math Talks").scale(1.6)
        subtitle = Tex("Manim Slides + HTML export").scale(0.9).next_to(title, DOWN)

        # Slide 1: blank -> press to start
        self.next_slide()

        # Slide 2: title visible
        self.play(FadeIn(title, shift=0.2 * UP), FadeIn(subtitle, shift=0.2 * DOWN))
        self.next_slide()

        # Slide 3: agenda visible
        self.play(title.animate.to_edge(UP), FadeOut(subtitle))
        bullets = BulletedList(
            "Write slides in Python",
            r"Advance with next\_slide()",
            "Export to HTML (Reveal.js)",
        ).scale(0.9)
        self.play(FadeIn(bullets, shift=0.3 * DOWN))
        self.next_slide()

