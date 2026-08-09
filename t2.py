from manim import *


class AIArchitecture(Scene):
    def construct(self):

        # ============================================================
        # CONFIG
        # ============================================================

        self.camera.background_color = "#0B0F19"

        # ============================================================
        # TITLE
        # ============================================================

        title = Text(
            "INTELLIGENT HR SYSTEM",
            font_size=38,
            weight=BOLD
        )

        subtitle = Text(
            "From employee activity to actionable insight",
            font_size=18,
            color=GRAY_B
        )

        title.to_edge(UP, buff=0.7)
        subtitle.next_to(title, DOWN, buff=0.15)

        self.play(
            FadeIn(title, shift=UP * 0.3),
            FadeIn(subtitle, shift=UP * 0.2),
            run_time=1
        )

        self.wait(0.5)

        # ============================================================
        # NODE FACTORY
        # ============================================================

        def create_node(label, description):

            box = RoundedRectangle(
                width=2.5,
                height=1.3,
                corner_radius=0.15,
                stroke_width=2
            )

            label_text = Text(
                label,
                font_size=22,
                weight=BOLD
            )

            desc_text = Text(
                description,
                font_size=13,
                color=GRAY_B
            )

            content = VGroup(
                label_text,
                desc_text
            ).arrange(
                DOWN,
                buff=0.12
            )

            content.move_to(box)

            return VGroup(box, content)

        # ============================================================
        # NODES
        # ============================================================

        mobile = create_node(
            "MOBILE APP",
            "Employee activity"
        )

        backend = create_node(
            "BACKEND",
            "Process & validate"
        )

        ai = create_node(
            "AI ENGINE",
            "Detect patterns"
        )

        insight = create_node(
            "INSIGHT",
            "Actionable result"
        )

        mobile.move_to(LEFT * 5)
        backend.move_to(LEFT * 1.7)
        ai.move_to(RIGHT * 1.7)
        insight.move_to(RIGHT * 5)

        nodes = VGroup(
            mobile,
            backend,
            ai,
            insight
        )

        # ============================================================
        # CONNECTIONS
        # ============================================================

        arrow1 = Arrow(
            mobile.get_right(),
            backend.get_left(),
            buff=0.2,
            stroke_width=3
        )

        arrow2 = Arrow(
            backend.get_right(),
            ai.get_left(),
            buff=0.2,
            stroke_width=3
        )

        arrow3 = Arrow(
            ai.get_right(),
            insight.get_left(),
            buff=0.2,
            stroke_width=3
        )

        arrows = VGroup(
            arrow1,
            arrow2,
            arrow3
        )

        # ============================================================
        # INTRO NODES
        # ============================================================

        self.play(
            LaggedStart(
                *[
                    FadeIn(node, shift=DOWN * 0.3)
                    for node in nodes
                ],
                lag_ratio=0.15
            ),
            run_time=1.8
        )

        # ============================================================
        # CONNECTIONS
        # ============================================================

        self.play(
            LaggedStart(
                *[
                    GrowArrow(arrow)
                    for arrow in arrows
                ],
                lag_ratio=0.15
            ),
            run_time=1.2
        )

        self.wait(0.5)

        # ============================================================
        # DATA PACKET
        # ============================================================

        packet = Dot(
            radius=0.09
        )

        packet.move_to(mobile.get_right())

        self.play(
            FadeIn(packet, scale=0.5)
        )

        # MOBILE → BACKEND

        self.add_sound(
            "minecraft_click.mp3",
            gain=-3
        )

        self.play(
            packet.animate.move_to(
                backend.get_left()
            ),
            run_time=1
        )

        # BACKEND → AI

        self.add_sound(
            "minecraft_click.mp3",
            gain=-3
        )

        self.play(
            packet.animate.move_to(
                ai.get_left()
            ),
            run_time=1
        )

        # ============================================================
        # AI PROCESSING
        # ============================================================

        processing_text = Text(
            "PROCESSING",
            font_size=16,
            color=GRAY_B
        )

        processing_text.next_to(
            ai,
            DOWN,
            buff=0.25
        )

        self.play(
            FadeIn(processing_text)
        )

        # rotating ring

        ring = Circle(
            radius=0.8,
            stroke_width=3
        )

        ring.move_to(ai)

        self.play(
            Create(ring),
            run_time=0.5
        )

        self.play(
            Rotate(
                ring,
                angle=TAU,
                run_time=1.5
            )
        )

        # ============================================================
        # AI → INSIGHT
        # ============================================================

        self.play(
            FadeOut(ring),
            FadeOut(processing_text)
        )

        self.add_sound(
            "minecraft_click.mp3",
            gain=-3
        )

        self.play(
            packet.animate.move_to(
                insight.get_left()
            ),
            run_time=1
        )

        # ============================================================
        # RESULT
        # ============================================================

        result = Text(
            "ACTIONABLE INSIGHT GENERATED",
            font_size=20,
            weight=BOLD
        )

        result.next_to(
            insight,
            DOWN,
            buff=0.3
        )

        self.play(
            FadeIn(result, shift=UP * 0.2),
            insight.animate.scale(1.08),
            run_time=0.7
        )

        self.wait(2)

        # ============================================================
        # OUTRO
        # ============================================================

        self.play(
            FadeOut(
                VGroup(
                    title,
                    subtitle,
                    nodes,
                    arrows,
                    packet,
                    result
                )
            ),
            run_time=1
        )

        final = Text(
            "DATA → INTELLIGENCE → DECISION",
            font_size=34,
            weight=BOLD
        )

        self.play(
            Write(final),
            run_time=1
        )

        self.wait(2)