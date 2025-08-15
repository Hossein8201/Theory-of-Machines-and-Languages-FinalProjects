from collections import defaultdict

# Utility: check if a symbol is terminal
def is_terminal(symbol):
    return symbol.islower() or not symbol.isalpha()

# Main CFG to GNF converter class
class CFGtoGNFConverter:
    def __init__(self, cfg, start_symbol):
        self.cfg = cfg              # Input CFG: dict of variable -> list of productions (list of symbols)
        self.start_symbol = start_symbol
        self.variables = set(cfg.keys())
        self.gnf = defaultdict(list)
        self.terminal_map = {}      # terminal → new variable
          
    def eliminate_epsilon(self):
        """
        1. Eliminate ε-productions (nullable/λ-transitions)
        Remove rules like A → ε except for when it's the start symbol and ε is part of the language.
        """
        nullable = set()

        # 1. Find nullable variables
        changed = True
        while changed:
            changed = False
            for var in self.cfg:
                for prod in self.cfg[var]:
                    if prod == ['ε'] or all(symbol in nullable for symbol in prod):
                        if var not in nullable:
                            nullable.add(var)
                            changed = True

        # 2. Generate new productions
        new_cfg = defaultdict(list)
        for var in self.cfg:
            for prod in self.cfg[var]:
                if prod == ['ε']:
                    continue  # remove ε-productions
                # Include subsets with nullable symbols removed
                indices = [i for i, sym in enumerate(prod) if sym in nullable]
                for mask in range(1 << len(indices)):
                    temp = prod[:]
                    for bit, idx in enumerate(indices):
                        if (mask >> bit) & 1:
                            temp[idx] = None
                    candidate = [sym for sym in temp if sym is not None]
                    if candidate not in new_cfg[var]:
                        new_cfg[var].append(candidate)
        self.cfg = new_cfg
        
    def eliminate_unit_productions(self):
        """
        2. Eliminate Unit Productions
        Remove transitions of the form A → B where both are non-terminals.
        """
        unit_pairs = set()

        # 1. Find all unit pairs (A → B)
        for A in self.cfg:
            for prod in self.cfg[A]:
                if len(prod) == 1 and prod[0] in self.cfg:
                    unit_pairs.add((A, prod[0]))

        # 2. Closure of unit pairs
        changed = True
        while changed:
            changed = False
            new_pairs = unit_pairs.copy()
            for (A, B) in unit_pairs:
                for (C, D) in unit_pairs:
                    if B == C and (A, D) not in new_pairs:
                        new_pairs.add((A, D))
                        changed = True
            unit_pairs = new_pairs

        # 3. Add indirect productions
        new_cfg = defaultdict(list)
        for A in self.cfg:
            for prod in self.cfg[A]:
                if len(prod) != 1 or prod[0] not in self.cfg:
                    new_cfg[A].append(prod)

        for (A, B) in unit_pairs:
            for prod in self.cfg[B]:
                if len(prod) != 1 or prod[0] not in self.cfg:
                    if prod not in new_cfg[A]:
                        new_cfg[A].append(prod)

        self.cfg = new_cfg
        
    def eliminate_useless(self):
        """
        3. Eliminate Useless Symbols
        Remove:
            Non-terminals that can't derive terminals
            Non-terminals that are unreachable from the start symbol
        """ 
        generating = set()
        # 1. Find generating variables
        changed = True
        while changed:
            changed = False
            for var in self.cfg:
                for prod in self.cfg[var]:
                    if all(is_terminal(sym) or sym in generating for sym in prod):
                        if var not in generating:
                            generating.add(var)
                            changed = True

        reachable = set()
        # 2. Find reachable variables
        def dfs(var):
            if var in reachable:
                return
            reachable.add(var)
            for prod in self.cfg.get(var, []):
                for sym in prod:
                    if sym in self.cfg:
                        dfs(sym)
        dfs(self.start_symbol)

        # 3. Filter CFG
        new_cfg = defaultdict(list)
        for var in self.cfg:
            if var in generating and var in reachable:
                for prod in self.cfg[var]:
                    if all(sym in generating or is_terminal(sym) for sym in prod):
                        new_cfg[var].append(prod)

        self.cfg = new_cfg
        
    def remove_left_recursion(self):
        """
        4. Eliminate Left Recursion
        Modify productions like A → Aα | β to remove immediate left recursion.
        """
        new_cfg = defaultdict(list)
        for var in list(self.cfg.keys()):
            alpha = []  # A → Aα
            beta = []   # A → β
            for prod in self.cfg[var]:
                if prod and prod[0] == var:
                    alpha.append(prod[1:])
                else:
                    beta.append(prod)

            if alpha:
                new_var = var + "'"
                while new_var in self.cfg:
                    new_var += "'"
                for b in beta:
                    new_cfg[var].append(b + [new_var])
                for a in alpha:
                    new_cfg[new_var].append(a + [new_var])
                new_cfg[new_var].append(['ε'])
            else:
                new_cfg[var].extend(self.cfg[var])
        self.cfg = new_cfg
        
    def replace_terminals(self):
        """
        For every terminal symbol in a non-starting position,
        replace it with a new variable.
        """
        updated_cfg = defaultdict(list)

        for var in self.cfg:
            for prod in self.cfg[var]:
                new_prod = []
                for i, sym in enumerate(prod):
                    if is_terminal(sym) and (i != 0 and len(prod) > 1):
                        if sym not in self.terminal_map:
                            new_var = chr(ord('A') + len(self.terminal_map))
                            self.terminal_map[sym] = new_var
                        new_prod.append(self.terminal_map[sym])
                    else:
                        new_prod.append(sym)
                updated_cfg[var].append(new_prod)

        # Add new rules like A → a
        for term, var in self.terminal_map.items():
            updated_cfg[var].append([term])
            self.variables.add(var)

        self.cfg = updated_cfg
        
    def convert_to_gnf(self):
        """
        Converts CFG to GNF: A → aα
        Handles non-terminals at the beginning of a production by recursively expanding.
        """
        self.replace_terminals()

        def expand_first_terminal(prod):
            """
            Recursively replace the first non-terminal in a production
            with its GNF-producing alternatives.
            """
            if not prod:
                return []

            first, rest = prod[0], prod[1:]
            results = []

            if is_terminal(first):
                return [[first] + rest]

            # first is a non-terminal: expand its productions
            for sub_prod in self.cfg[first]:
                expanded = expand_first_terminal(sub_prod + rest)
                results.extend(expanded)
            return results

        # Expand all productions
        for var in self.cfg:
            for prod in self.cfg[var]:
                expanded_productions = expand_first_terminal(prod)
                for p in expanded_productions:
                    if p and is_terminal(p[0]):
                        self.gnf[var].append(p)
        return self.gnf

    def print_gnf(self):
        print("GNF Grammar:")
        for var in sorted(self.gnf.keys()):
            print(f"{var} → ", end="")
            print(" | ".join("".join(p) for p in self.gnf[var]))