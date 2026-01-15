from manim import *
import numpy as np

class WhiteTaraGridOverlay(Scene):
    def construct(self):
        SOR = 0.12
        seat_y = -3.0
        def to_y(s): return seat_y + s*SOR
        def to_w(s): return s * SOR

        # Grid
        grid = VGroup(*[Line(LEFT*3.5, RIGHT*3.5, color=BLUE_E, stroke_opacity=0.4).move_to(to_y(y)*UP) for y in [0, 12, 24, 36, 40, 48, 52, 60]])
        grid.add(Line(UP*4, DOWN*4, color=GRAY_A, stroke_opacity=0.6))
        
        # Labels
        labels = VGroup(*[Text(f"{y}s", font_size=10, color=BLUE_B).move_to(to_y(y)*UP + 3.7*RIGHT) for y in [0, 12, 24, 36, 40, 48, 52, 60]])

        # Deity
        face = Ellipse(width=to_w(10), height=to_w(12), color=WHITE).move_to(to_y(46)*UP)
        torso = VMobject(color=WHITE).set_points_as_corners([[to_w(12), to_y(36), 0], [to_w(10), to_y(24), 0], [to_w(6), to_y(12), 0], [to_w(14), seat_y, 0], [-to_w(14), seat_y, 0], [-to_w(6), to_y(12), 0], [-to_w(10), to_y(24), 0], [-to_w(12), to_y(36), 0]]).make_smooth()
        
        hand_r, hand_l = [to_w(22), to_y(10), 0], [-to_w(6), to_y(24), 0]
        eyes = VGroup(*[Dot(radius=0.04, color=YELLOW).move_to(p) for p in [[to_w(2.5), to_y(48), 0], [-to_w(2.5), to_y(48), 0], [0, to_y(52), 0], hand_r, hand_l, [to_w(6), to_y(8), 0], [-to_w(6), to_y(8), 0]]])

        # Animation
        self.play(Create(grid), Write(labels))
        self.play(Create(face), Create(torso))
        self.play(FadeIn(eyes, lag_ratio=0.2))
        self.play(grid.animate.set_stroke(opacity=0.1), labels.animate.set_fill(opacity=0.1))
        self.wait(2)
