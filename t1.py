from manim import *


class SystemFlow(Scene):
    def construct(self):
        # =========================
        # OBJECTS
        # =========================

        user = VGroup(
            Circle(radius=0.6),
            Text("USER").scale(0.35)
        )

        api = VGroup(
            RoundedRectangle(width=2.4, height=1.2),
            Text("API SERVER").scale(0.4)
        )

        database = VGroup(
            RoundedRectangle(width=2.4, height=1.2),
            Text("DATABASE").scale(0.4)
        )

        # Position
        user.to_edge(LEFT)
        api.move_to(ORIGIN)
        database.to_edge(RIGHT)

        # Arrows
        user_to_api = Arrow(
            user.get_right(),
            api.get_left(),
            buff=0.2
        )

        api_to_db = Arrow(
            api.get_right(),
            database.get_left(),
            buff=0.2
        )

        # =========================
        # INTRO
        # =========================

        self.play(
            FadeIn(user),
            FadeIn(api),
            FadeIn(database),
        )

        self.wait(0.5)

        # =========================
        # FLOW
        # =========================

        self.play(
            GrowArrow(user_to_api),
            run_time=0.5
        )

        self.add_sound("minecraft_click.mp3", gain=-3)

        self.play(
            GrowArrow(api_to_db),
            run_time=0.5
        )

        self.add_sound("minecraft_click.mp3", gain=-3)

        # =========================
        # DATA
        # =========================

        request = Dot()
        request.move_to(user.get_right())

        self.play(
            FadeIn(request)
        )

        self.play(
            request.animate.move_to(api.get_left()),
            run_time=1
        )

        self.add_sound("minecraft_click.mp3", gain=-3)

        self.play(
            request.animate.move_to(database.get_left()),
            run_time=1
        )

        self.add_sound("minecraft_click.mp3", gain=-3)

        self.wait(1)