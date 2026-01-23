from manim import *
from slides.base import BaseSlide


# ---------------------------
# Slide 1: Title
# ---------------------------

class TitleSlide(BaseSlide):
    def construct(self) -> None:
        title = self.title("A Simple Manim Slides Deck")
        subtitle = self.subtitle("From math to visualization").next_to(title, DOWN)

        self.pause()  # start blank

        self.play(FadeIn(title, shift=0.3 * UP))
        self.play(FadeIn(subtitle, shift=0.3 * DOWN))
        self.pause()


# ---------------------------
# Slide 2: Table of contents
# ---------------------------

class TableOfContents(BaseSlide):
    def construct(self) -> None:
        title = self.title("Outline").to_edge(UP)

        contents = self.bullets(
            "Motivation",
            r"The function $f(x) = x \sin(x)$",
            "Visualizing the graph",
        )
        contents.next_to(title, DOWN, buff=0.6).to_edge(LEFT)

        self.pause()
        self.play(FadeIn(title, shift=0.2 * UP))
        self.pause()
        self.play(FadeIn(contents, shift=0.2 * DOWN))
        self.pause()


# ---------------------------
# Slide 3: Function → graph
# ---------------------------

class FunctionToGraph(BaseSlide):
    def construct(self) -> None:
        # Step 1: write the function in the center
        func = MathTex(r"f(x) = x \sin(x)").scale(1.4)

        self.pause()
        self.play(Write(func))
        self.pause()

        # Step 2: move function to corner
        self.play(func.animate.scale(0.7).to_corner(UL))
        self.pause()

        # Step 3: axes and graph
        axes = Axes(
            x_range=[-10, 10, 2],
            y_range=[-10, 10, 2],
            x_length=9,
            y_length=5,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.5)

        graph = axes.plot(
            lambda x: x * np.sin(x),
            x_range=[-10, 10],
            color=BLUE,
        )

        labels = axes.get_axis_labels(MathTex("x"), MathTex("y"))

        self.play(Create(axes), FadeIn(labels))
        self.play(Create(graph))
        self.pause()

