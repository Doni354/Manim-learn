from manim import *

class HelloManim(Scene):
    def construct(self):
        user = Circle(radius=0.7)
        user_text = Text("User").scale(0.5)
        
        app = RoundedRectangle(width=2.5,height=1.2)
        app_text = Text("Mobile App").scale(0.5)
        
        userG = VGroup(user,user_text)
        
        userG.to_edge(LEFT)
        app.move_to(ORIGIN)
        app_text.move_to(app)
        
        panah = Arrow(
            userG.get_right(),
            app.get_left(),
        )
        
        titik = Dot()
        titik.move_to(userG.get_right())
        
        self.play(Create(user),Create(app),run_time=0.5)
        self.play(Write(user_text),Write(app_text),run_time=0.5)
        
        self.play(GrowArrow(panah), rate_func=smooth, run_time=1.5)
        self.play(titik.animate.move_to(app.get_left()).scale(1.5), run_time=1)
        self.wait()