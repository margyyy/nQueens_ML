import numpy as np
import random

class nQueens:
    def __init__(self, dimension):
        self.queens = list()
        self.conflicts = list()
        self.dimension = dimension

        self.matrix = np.zeros((dimension, dimension), dtype=int)

        self.get_queens_position()
        self.get_conflicts()

    def get_queens_position(self):
        self.queens = []
        for i in range(0, self.dimension):
            for j in range(0, self.dimension):
                if self.matrix[i,j] == 1:
                    self.queens.append([i,j])

    def get_conflicts(self):
        self.conflicts = []
        for i in range(len(self.queens)):
            r1, c1 = self.queens[i]
            for j in range(i + 1, len(self.queens)):
                r2, c2 = self.queens[j]
                if r1 == r2 or c1 == c2 or abs(r1 - r2) == abs(c1 - c2):
                    self.conflicts.append((self.queens[i], self.queens[j]))
        return self.conflicts

    def get_num_conflicts(self):
        return len(self.conflicts)
        
class HillClimbing(nQueens):
    def init_random_queens(self):
        for i in range(0, self.dimension):
            rand_pos = random.randint(0, self.dimension - 1)
            self.matrix[rand_pos,i] = 1

    def __init__(self, dimension):
        self.queens = list()
        self.conflicts = list()
        self.dimension = dimension

        self.matrix = np.zeros((dimension, dimension), dtype=int)
        self.init_random_queens()

        self.get_queens_position()
        self.get_conflicts()        

    def run():
        print("helllooo")