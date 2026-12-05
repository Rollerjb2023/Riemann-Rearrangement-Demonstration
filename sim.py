"""
Brandon Roller, Oct 1, 2023

Demonstrates the Riemann Rearrangement Theorem using the terms of the
alternating harmonic series to converge to a given value.
"""


# Must install these packages using pip
import pygame as pg
import numpy as np


# Window setup
pg.init()
window = pg.display.set_mode((700, 700))
pg.display.set_caption("Riemann Rearrangement Simulator")


class Graph:

    def __init__(self, target):
        self.target = target

        self.terms = [0.0, 1.0]  # List of terms added to the series
        self.partial_sums = [0.0, 1.0]  # List of partial sums of the series

        self.pos_terms = 1  # Keeps track of the last positive term added to the series
        self.neg_terms = 0  # Keeps track of the last negative term added to the series
        self.max_sum = 1  # Maximum partial sum

        self.y_scale = 1  # How much to shrink/expand the y-axis to fit everything
        if self.target >= 1:
            self. y_scale = 500/self.target
        else:
            self.y_scale = 500

        self.font = pg.font.Font('freesansbold.ttf', 15)  # Font used when drawing text

    def next(self):

        # Determines the next term to add to the series
        if self.partial_sums[-1] < self.target:
            self.pos_terms += 2
            next_term = 1 / self.pos_terms
        elif self.partial_sums[-1] > self.target:
            self.neg_terms += 2
            next_term = -1 / self.neg_terms
        else:  # If we somehow successfully converged, do nothing
            return

        # Updates the lists
        self.terms.append(next_term)
        self.partial_sums.append(self.partial_sums[-1] + next_term)
        if self.partial_sums[-1] > self.max_sum:
            self.max_sum = self.partial_sums[-1]

    def draw(self):

        # y-axis
        text = self.font.render("Partial Sum", True, (0, 0, 0))
        text_rect = text.get_rect()
        text_rect.bottomright = (100, 75)
        window.blit(text, text_rect)
        pg.draw.line(
            window,
            (0, 0, 0),
            (75, 75),
            (75, 625),
            5
        )

        # x-axis
        text = self.font.render("Terms", True, (0, 0, 0))
        text_rect = text.get_rect()
        text_rect.topleft = (630, 625)
        window.blit(text, text_rect)
        pg.draw.line(
            window,
            (0, 0, 0),
            (75, 625),
            (625, 625),
            5
        )

        # Line at y=target
        text = self.font.render(str(round(self.target, 6)), True, (100, 100, 100))
        text_rect = text.get_rect()
        text_rect.topright = (70, 625 - self.y_scale * self.target)
        window.blit(text, text_rect)
        pg.draw.line(
            window,
            (100, 100, 100),
            (75, 625-self.y_scale*self.target),
            (625, 625-self.y_scale*self.target),
            2
        )

        # Line at y=1
        text = self.font.render("1", True, (100, 100, 100))
        text_rect = text.get_rect()
        text_rect.topright = (70, 625 - self.y_scale)
        window.blit(text, text_rect)
        pg.draw.line(
            window,
            (100, 100, 100),
            (75, 625 - self.y_scale),
            (625, 625 - self.y_scale),
            2
        )

        x_scale = 500/(len(self.terms)-1)

        # Line at x= (# of terms)
        text = self.font.render(str(len(self.terms)-1), True, (100, 100, 100))
        text_rect = text.get_rect()
        text_rect.topleft = (575, 630)
        window.blit(text, text_rect)
        pg.draw.line(
            window,
            (100, 100, 100),
            (575, 75),
            (575, 625),
            2
        )

        # Line at x= (1/3 # of terms)
        text = self.font.render(str(round((len(self.terms) - 1)/3)), True, (100, 100, 100))
        text_rect = text.get_rect()
        text_rect.topleft = (75+round((len(self.terms) - 1)/3)*x_scale, 630)
        window.blit(text, text_rect)
        pg.draw.line(
            window,
            (100, 100, 100),
            (75+round((len(self.terms) - 1)/3)*x_scale, 75),
            (75+round((len(self.terms) - 1)/3)*x_scale, 625),
            2
        )

        # Line at x= (2/3 # of terms)
        text = self.font.render(str(round((len(self.terms) - 1) * 2 / 3)), True, (100, 100, 100))
        text_rect = text.get_rect()
        text_rect.topleft = (75 + round((len(self.terms) - 1) * 2 / 3) * x_scale, 630)
        window.blit(text, text_rect)
        pg.draw.line(
            window,
            (100, 100, 100),
            (75 + round((len(self.terms) - 1) * 2 / 3) * x_scale, 75),
            (75 + round((len(self.terms) - 1) * 2 / 3) * x_scale, 625),
            2
        )

        # Draws lines between the points (term #, partial sum)
        for s in range(1, len(self.partial_sums)):
            pg.draw.line(
                window,
                (255, 0, 0),
                (75+(s-1)*x_scale, 625-self.y_scale*self.partial_sums[(s-1)]),
                (75+s*x_scale, 625-self.y_scale*self.partial_sums[s]),
                2
            )


def main():

    pg.display.update()

    # Variables for your use
    pi = np.pi
    e = np.e
    ln2 = np.log(2)

    graph = Graph(pi)  # Instantiates a graph object that converges on the value passed

    run = True
    while run:

        # Event handling
        for e in pg.event.get():
            if e.type == pg.QUIT:  # Window quit button pressed
                run = False
                break

        window.fill((255, 255, 255))  # Blank white background

        graph.draw()  # Draws the graph

        graph.next()  # Adds a term to the series

        pg.display.update()  # Updates the screen
        pg.time.Clock().tick(30)  # Tells the sim to run at 30 frames per second


if __name__ == "__main__":  # Python main method
    main()
    pg.display.quit()
    exit(0)
