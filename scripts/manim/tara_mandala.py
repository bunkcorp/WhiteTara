from manim import *
import numpy as np

class TaraMandalaTibetan(Scene):
    def construct(self):
        SOR = 0.12
        seat_y = -3.0
        
        syll_data = [("ཏཱྃ", GREEN), ("ཨེ", WHITE), ("བྃ", BLUE), ("ལྃ", YELLOW), ("ཡྃ", GREEN), ("རྃ", RED)]
        syllables = VGroup(*[Text(t, font="Serif", color=c).scale(0.6).move_to(i*0.7*UP + 2*LEFT) for i, (t, c) in enumerate(syll_data)])
        
        self.add(Text("Syllable Manifestation: Tibetan Uchen", font_size=20, color=GRAY).to_edge(UP))
        self.play(Write(syllables[0])) # tāṁ
        self.play(FadeIn(syllables[1:], shift=UP, lag_ratio=0.5))
        self.play(syllables.animate.scale(0.8).to_corner(UL))

        lotus = VGroup(*[Ellipse(width=6, height=3, color=c, fill_opacity=0.15).rotate(i*PI/2) for i, c in enumerate([BLUE, YELLOW, RED, GREEN])])
        square = Rectangle(width=4, height=4, color=WHITE, stroke_width=4)
        fence = DashedVMobject(Rectangle(width=4.5, height=4.5, color=GRAY_A), num_dashes=40)
        
        self.play(Create(lotus))
        self.play(Create(square), Create(fence))

        def mk_tara_from_seed(seed_text, color, pos, attr_type):
            seed = Text(seed_text, font="Serif", color=color).scale(0.4).move_to(pos)
            self.play(Write(seed), run_time=0.5)
            t_dot = Dot(color=color).scale(1.5).move_to(pos)
            if attr_type == "Trident": attr = Triangle(color=color).scale(0.1).next_to(t_dot, UP, buff=0.05)
            elif attr_type == "Sword": attr = Line(UP*0.2, DOWN*0.2, color=color).next_to(t_dot, UP, buff=0.05)
            elif attr_type == "Wheel": attr = Circle(radius=0.1, color=color).next_to(t_dot, UP, buff=0.05)
            elif attr_type == "Parasol": attr = Arc(radius=0.2, start_angle=0, angle=PI, color=color).next_to(t_dot, UP, buff=0.05)
            else: attr = Dot(color=color).scale(0.5).next_to(t_dot, UP, buff=0.05)
            self.play(ReplacementTransform(seed, t_dot), FadeIn(attr), run_time=1)

        mk_tara_from_seed("ཏཱྃ", GREEN, ORIGIN, "Boon") # Center
        mk_tara_from_seed("ཏཱྃ", BLUE, 1.2*RIGHT, "Trident") # East
        mk_tara_from_seed("རེ", YELLOW, 1.2*DOWN, "Sword") # South
        mk_tara_from_seed("ཏུ", RED, 1.2*LEFT, "Wheel") # West
        mk_tara_from_seed("ཏཱྃ", GREEN, 1.2*UP, "Parasol") # North

        rainbow = Annulus(inner_radius=0, outer_radius=12, fill_opacity=0.1).set_color_by_gradient(RED, GREEN, BLUE, PURPLE)
        self.play(FadeIn(rainbow), run_time=4)
        self.wait(2)
