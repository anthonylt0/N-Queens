MRV = 1
FC = 2
AC3 = 3


class nQueens:

    def __init__(self, n, mrv=False, inference=None):

        self.n = n
        self.assignment = [-1] * n
        self.domain = [list(range(n)) for _ in range(n)]
        self.unassigned_columns = [i for i in range(n)]
        self.backtrack_counter = 0

        if mrv:
            if inference == FC:
                self.solve_and_print(self.backtrack, self.select_next_variable_mrv, self.forward_checking)
            elif inference == AC3:
                self.solve_and_print(self.backtrack, self.select_next_variable_mrv, self.ac3)
            else:
                self.solve_and_print(self.backtrack, self.select_next_variable_mrv)
        else:
            if inference == FC:
                self.solve_and_print(self.backtrack, self.select_next_variable, self.forward_checking)
            elif inference == AC3:
                self.solve_and_print(self.backtrack, self.select_next_variable, self.ac3)
            else:
                self.solve_and_print(self.backtrack, self.select_next_variable)

    def select_next_variable(self):
        return self.unassigned_columns[0]

    def select_next_variable_mrv(self):
        min_values = float("inf")
        min_var = None

        for var in self.unassigned_columns:
            legal = 0
            for val in self.domain[var]:
                if self.is_consistent(var, val):
                    legal += 1

            if legal < min_values:
                min_values = legal
                min_var = var

        return min_var

    def is_consistent(self, col, row):
        for c in range(self.n):
            if c not in self.unassigned_columns and c != col:
                r = self.assignment[c]
                if r == row or abs(c - col) == abs(r - row):
                    return False
        return True

    def is_pair_consistent(self, col1, row1, col2, row2):
        if row1 == row2:
            return False
        if abs(col1 - col2) == abs(row1 - row2):
            return False
        return True

    def forward_checking(self, var):

        new_domain = [d.copy() for d in self.domain]

        for col in self.unassigned_columns:
            if col != var:
                filtered = []
                for val in new_domain[col]:
                    if self.is_pair_consistent(var, self.assignment[var], col, val):
                        filtered.append(val)

                if not filtered:
                    return False

                new_domain[col] = filtered

        return new_domain

    def ac3(self, var):

        new_domain = [d.copy() for d in self.domain]

        queue = []
        for col in self.unassigned_columns:
            if col != var:
                queue.append((col, var))
                queue.append((var, col))

        while queue:
            xi, xj = queue.pop(0)

            if self.revise(new_domain, xi, xj):

                if len(new_domain[xi]) == 0:
                    return False

                for xk in self.unassigned_columns:
                    if xk != xi and xk != xj:
                        queue.append((xk, xi))

        return new_domain

    def revise(self, domain, xi, xj):
        revised = False
        to_remove = []

        for val_i in domain[xi]:
            supported = False

            for val_j in domain[xj]:
                if self.is_pair_consistent(xi, val_i, xj, val_j):
                    supported = True
                    break

            if not supported:
                to_remove.append(val_i)

        for val in to_remove:
            domain[xi].remove(val)
            revised = True

        return revised

    def backtrack(self, select_variable, inference=None):

        self.backtrack_counter += 1

        if not self.unassigned_columns:
            return self.assignment

        var = select_variable()

        original_domain = [d.copy() for d in self.domain]

        for val in self.domain[var]:

            if self.is_consistent(var, val):

                self.assignment[var] = val
                self.unassigned_columns.remove(var)

                if inference:
                    new_domain = inference(var)
                    if new_domain is False:
                        self.assignment[var] = -1
                        self.unassigned_columns.append(var)
                        continue
                    self.domain = new_domain

                result = self.backtrack(select_variable, inference)

                if result:
                    return result

                self.assignment[var] = -1
                self.unassigned_columns.append(var)
                self.domain = [d.copy() for d in original_domain]

        return []

    def solve_and_print(self, backtrack_method, select_method, inference=None):

        self.solution = backtrack_method(select_method, inference)

        if not self.solution:
            print(f"No solution for {self.n}-Queens")
            return

        print("Solution:", self.solution)

        for r in range(self.n):
            for c in range(self.n):
                if self.solution[c] == r:
                    print("Q", end=" ")
                else:
                    print("-", end=" ")
            print()

        print("Backtracks:", self.backtrack_counter)

