from manim import *
import numpy as np

class WhiteTara(Scene):
    def construct(self):
        # --- 1. PARAMETERS & CONFIG ---
        U = 1.5  # Base Unit: Face Height
        
        # Traditional Proportions (Peaceful Female)
        config = {
            "face_h": 1.0 * U,
            "face_w": 0.85 * U,
            "neck_h": 0.3 * U,
            "torso_h": 2.5 * U,
            "waist_w": 0.7 * U,
            "shoulder_w": 2.0 * U,
            "hip_w": 1.2 * U,
            "lotus_r": 1.8 * U,
            "eye_w": 0.25 * U,
            "eye_h": 0.12 * U,
        }

        # --- 2. LAYERS ---
        grid_layer = VGroup()
        outline_layer = VGroup()
        detail_layer = VGroup()

        # --- 3. GEOMETRY: CENTRAL AXIS & GRID ---
        axis = Line(UP * 4, DOWN * 4, color=GRAY_B, stroke_width=1)
        grid_layer.add(axis)

        # Horizontal references
        face_y = 2.0
        brow_y = face_y + 0.1 * U
        chin_y = face_y - 0.5 * U
        neck_bottom_y = chin_y - config["neck_h"]
        navel_y = neck_bottom_y - 1.2 * U
        lotus_y = -2.5

        for y in [face_y + 0.5*U, brow_y, chin_y, lotus_y]:
            line = Line(LEFT*2.5, RIGHT*2.5, color=BLUE_E, stroke_width=0.5).move_to(y * UP)
            grid_layer.add(line)

        self.play(Create(grid_layer), run_time=1)

        # --- 4. THE FACE & EYES (Bezier) ---
        face_outline = Ellipse(
            width=config["face_w"], 
            height=config["face_h"], 
            color=WHITE, stroke_width=2
        ).move_to(face_y * UP)
        outline_layer.add(face_outline)

        def get_sacred_eye(width, height, vertical=False):
            eye = VMobject()
            l, r, t, b = LEFT*width/2, RIGHT*width/2, UP*height/2, DOWN*height/2
            p1, p2, p3, p4 = l, l+t*1.5+r*0.5, r, r+b*1.5+l*0.5
            eye.set_points_as_corners([p1, p2, p3, p4, p1]).make_smooth()
            if vertical: eye.rotate(PI/2)
            return eye.set_color(WHITE).set_stroke(width=1)

        eyes = VGroup()
        # 1-2: Face Eyes
        eyes.add(get_sacred_eye(config["eye_w"], config["eye_h"]).move_to([0.22*U, brow_y, 0]))
        eyes.add(get_sacred_eye(config["eye_w"], config["eye_h"]).move_to([-0.22*U, brow_y, 0]))
        # 3: Wisdom Eye
        eyes.add(get_sacred_eye(config["eye_w"]*0.8, config["eye_h"]*0.8, vertical=True).move_to([0, brow_y + 0.2*U, 0]))
        
        # 4-5: Hand Eyes
        eyes.add(get_sacred_eye(config["eye_w"]*0.7, config["eye_h"]*0.7).move_to([1.2*U, -0.5*U, 0]))
        eyes.add(get_sacred_eye(config["eye_w"]*0.7, config["eye_h"]*0.7).move_to([-1.2*U, -0.5*U, 0]))
        
        # 6-7: Foot Eyes
        eyes.add(get_sacred_eye(config["eye_w"]*0.7, config["eye_h"]*0.7).move_to([0.6*U, -2.2*U, 0]))
        eyes.add(get_sacred_eye(config["eye_w"]*0.7, config["eye_h"]*0.7).move_to([-0.6*U, -2.2*U, 0]))

        detail_layer.add(eyes)

        # --- 5. THE BODY (Torso) ---
        torso = VMobject(color=WHITE, stroke_width=2)
        shoulders_y = neck_bottom_y
        torso_pts = [
            [config["shoulder_w"]/2, shoulders_y, 0],   
            [config["waist_w"]/2, navel_y, 0],          
            [config["hip_w"]/2, lotus_y + 0.5*U, 0],    
            [-config["hip_w"]/2, lotus_y + 0.5*U, 0],   
            [-config["waist_w"]/2, navel_y, 0],         
            [-config["shoulder_w"]/2, shoulders_y, 0],  
        ]
        torso.set_points_as_corners(torso_pts).make_smooth()
        outline_layer.add(torso)

        # --- 6. LOTUS SEAT ---
        lotus_seat = VGroup()
        num_petals = 12
        for i in range(num_petals):
            angle = i * (2 * PI / num_petals)
            petal = get_sacred_eye(U*0.6, U*0.3)
            petal.move_to(
                [config["lotus_r"] * np.cos(angle), lotus_y + 0.3 * np.sin(angle), 0]
            ).rotate(angle + PI/2)
            petal.set_color(PINK)
            lotus_seat.add(petal)
        
        detail_layer.add(lotus_seat)

        # --- 7. ANIMATION ---
        self.play(Create(face_outline), Create(torso))
        self.play(Create(lotus_seat), lag_ratio=0.1)
        self.play(FadeIn(eyes, lag_ratio=0.2))

        self.wait(2)
