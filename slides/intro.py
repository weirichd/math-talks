from manim import *

from slides.base import BaseSlide, SectionSlide, ContentSlide

class Intro(BaseSlide):
    def construct(self):
        t = self.title("Math Talks")
        s = self.subtitle("Manim Slides + HTML export").next_to(t, DOWN)

        self.pause()

        # Slide 2: title visible
        self.play(FadeIn(t, shift=0.2 * UP), FadeIn(s, shift=0.2 * DOWN))
        self.pause()

        # Slide 3: agenda visible
        self.play(t.animate.to_edge(UP), FadeOut(s))
        b = self.bullets(
            "Write slides in Python",
            r"Advance with next\_slide()",
            "Export to HTML (Reveal.js)",
        )
        self.play(FadeIn(b, shift=0.3 * DOWN))
        self.next_slide()

class LinearSlide(ContentSlide):
    slide_title = "Linear Functions"

    def build_content(self) -> Mobject:
        return  self.bullets(
                "A linear function has the form",
                "$y = mx + b$",
    )

