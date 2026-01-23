from manim import *
from manim_slides import Slide


class BaseSlide(Slide):
    background_color = BLACK

    def setup(self) -> None:
        self.camera.background_color = self.background_color

    def pause(self) -> None:
        self.next_slide()

    def title(self, text: str, scale: float = 1.6) -> Tex:
        return Tex(text).scale(scale)

    def subtitle(self, text: str, scale: float = 0.9) -> Tex:
        return Tex(text).scale(scale)

    def bullets(self, *items: str, scale: float = 0.85, buff: float = 0.35) -> VGroup:
        lines = VGroup(*[Tex(s) for s in items]).arrange(DOWN, aligned_edge=LEFT, buff=buff)
        return lines.scale(scale)


class SectionSlide(BaseSlide):
    """
    Big centered section header.
    Override `section_title` and optionally `section_subtitle`.
    """

    section_title: str = "Section"
    section_subtitle: str | None = None

    def construct(self) -> None:
        t = self.title(self.section_title, scale=1.9)

        if self.section_subtitle:
            s = self.subtitle(self.section_subtitle, scale=0.95).next_to(t, DOWN, buff=0.4)
            group = VGroup(t, s).move_to(ORIGIN)
        else:
            group = t.move_to(ORIGIN)

        self.pause()               # start blank
        self.play(FadeIn(group))   # reveal section header
        self.pause()


class ContentSlide(BaseSlide):
    """
    Title at top, content below.
    Override `slide_title` and implement `build_content()`.
    """

    slide_title: str = "Title"

    def build_content(self) -> Mobject:
        # Override in subclasses.
        return VGroup()

    def construct(self) -> None:
        t = self.title(self.slide_title).to_edge(UP)

        content = self.build_content()
        content.next_to(t, DOWN, buff=0.6).to_edge(LEFT)

        self.pause()  # start blank
        self.play(FadeIn(t, shift=0.15 * UP))
        self.pause()

        # Default: show content all at once (keep it simple)
        self.play(FadeIn(content, shift=0.15 * DOWN))
        self.pause()

