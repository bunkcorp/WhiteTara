from manim import *
import numpy as np

class WhiteTaraGelug(Scene):
    def construct(self):
        SOR = 0.12  
        FACE = 12 * SOR
        
        p = {
            "usnisha_y": 20, # 12(face) + 4(crown) + 4(usnisha)
            "hairline_y": 12, "brow_y": 8, "nose_y": 4, "chin_y": 0,
            "neck_h": 4, "torso_h": 24, "pelvis_h": 12,
            "shoulder_w": 24, "waist_w": 12, "hip_w": 24, "knee_w": 48,
        }
        seat_y = -2.5
        def to_y(s): return seat_y + (s + 40) * SOR # 40 = offset to center body
        def to_w(s): return s * SOR

        grid = VGroup(*[Line(LEFT*2, RIGHT*2, color=BLUE_E, stroke_width=0.5).move_to(to_y(y)*UP) for y in [20, 12, 8, 4, 0, -4, -16, -28, -40]])
        grid.add(Line(UP*4, DOWN*4, color=GRAY_B, stroke_opacity=0.6))
        
        # Labels
        labels = VGroup(*[Text(f"{y}s", font_size=10, color=BLUE_B).move_to(to_y(y)*UP + 3.7*RIGHT) for y in [20, 12, 8, 4, 0, -4, -16, -28, -40]])

        # Deity
        face = Ellipse(width=to_w(10), height=to_w(12), color=WHITE).move_to(to_y(6)*UP)
        usnisha = ArcBetweenPoints(to_y(16)*UP + to_w(3)*LEFT, to_y(16)*UP + to_w(3)*RIGHT, radius=to_w(4), color=WHITE)
        
        torso = VMobject(color=WHITE).set_points_as_corners([
            [to_w(12), to_y(-4), 0], [to_w(10), to_y(-16), 0], [to_w(6), to_y(-28), 0], [to_w(14), to_y(-40), 0],
            [-to_w(14), to_y(-40), 0], [-to_w(6), to_y(-28), 0], [-to_w(10), to_y(-16), 0], [-to_w(12), to_y(-4), 0]
        ]).make_smooth() # Simple approximation

        hand_r, hand_l = [to_w(22), to_y(-30), 0], [-to_w(6), to_y(-16), 0]
        eyes = VGroup(*[Dot(radius=0.04, color=YELLOW).move_to(p) for p in [
            [to_w(2.5), to_y(8), 0], [-to_w(2.5), to_y(8), 0], [0, to_y(10), 0],
            hand_r, hand_l, [to_w(6), to_y(-32), 0], [-to_w(6), to_y(-32), 0]
        ]])

        title = Text("Gelug (Menri) Proportions: 12-Sor Face", font_size=24, color=GOLD).to_edge(UP)
        self.add(title, grid)
        self.play(Create(face), Create(usnisha), Create(torso))
        self.play(FadeIn(eyes, lag_ratio=0.2))
        self.wait(2)
