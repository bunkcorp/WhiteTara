from manim import *
import numpy as np

class CompleteWhiteTara(Scene):
    def construct(self):
        SOR = 0.12
        seat_y = -3.0
        def to_y(s): return seat_y + s*SOR
        def to_w(s): return s * SOR

        navel_y, heart_y, neck_y, chin_y, brow_y = to_y(12), to_y(24), to_y(36), to_y(40), to_y(48)

        aura = VGroup(
            Ellipse(width=6, height=8, color=WHITE, fill_opacity=0.05).move_to(ORIGIN),
            Circle(radius=1.5, color=WHITE, fill_opacity=0.1).move_to(2.5*UP)
        )
        
        face_center_y = to_y(46)
        face = Ellipse(width=to_w(12), height=to_w(12), color=WHITE).move_to(face_center_y*UP)
        
        torso = VMobject(color=WHITE).set_points_as_corners([
            [to_w(12), to_y(36), 0], [to_w(10), to_y(24), 0], [to_w(6), to_y(12), 0], [to_w(14), seat_y, 0],
            [-to_w(14), seat_y, 0], [-to_w(6), to_y(12), 0], [-to_w(10), to_y(24), 0], [-to_w(12), to_y(36), 0]
        ]).make_smooth()

        legs = VGroup(*[VMobject(color=WHITE).set_points_as_corners([
            [s*to_w(14), seat_y, 0], [s*to_w(28), seat_y+to_w(4), 0], [s*to_w(6), seat_y+to_w(8), 0]
        ]).make_smooth() for s in [1, -1]])

        hand_r_pos = [to_w(22), seat_y + to_w(10), 0]
        hand_l_pos = [-to_w(6), to_y(24), 0]
        
        stem_l = ArcBetweenPoints(hand_l_pos, [-to_w(18), to_y(44), 0], radius=4, color=GREEN_E)
        flower_l = Star(n=8, outer_radius=0.4, inner_radius=0.2, color=BLUE_B, fill_opacity=0.8).move_to(stem_l.get_end())
        
        eyes = VGroup(*[Dot(radius=0.04, color=YELLOW).move_to(p) for p in [
            [to_w(2.5), to_y(48), 0], [-to_w(2.5), to_y(48), 0], [0, to_y(52), 0],
            hand_r_pos, hand_l_pos, [to_w(6), seat_y+to_w(8), 0], [-to_w(6), seat_y+to_w(8), 0]
        ]])

        self.add(Text("White Tārā: Complete Gelug Iconography", font_size=24, color=WHITE).to_edge(UP))
        self.play(Create(aura))
        self.play(Create(face), Create(torso), Create(lotus))
        self.play(Create(stem_l), Create(flower_l))
        self.play(FadeIn(eyes, lag_ratio=0.2))
        self.wait(2)
