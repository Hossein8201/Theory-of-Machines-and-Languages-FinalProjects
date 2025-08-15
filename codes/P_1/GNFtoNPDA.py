# Define a class for the NPDA
class GNFtoNPDAConvertor:
    def __init__(self):
        self.states = {'q_start', 'q_loop', 'q_accept'}
        self.start_state = 'q_start'
        self.accept_state = 'q_accept'
        self.transitions = {}  # Transition function: (state, input, stack_top) → list of (next_state, stack_push)
        self.stack_start_symbol = 'Z'

    def add_transition(self, from_state, input_char, stack_top, to_state, stack_push):
        """
        Add a transition: δ(from_state, input_char, stack_top) = (to_state, stack_push)
        """
        key = (from_state, input_char, stack_top)
        if key not in self.transitions:
            self.transitions[key] = []
        self.transitions[key].append((to_state, stack_push))

    def print_transitions(self):
        print("NPDA Transitions:")
        for (state, input_char, stack_top), dests in self.transitions.items():
            for (next_state, stack_push) in dests:
                print(f"δ({state}, '{input_char}', '{stack_top}') → ({next_state}, '{stack_push}')")

    @staticmethod
    def gnf_to_npda(GNF, start_symbol):
        """
        Convert a grammar in GNF form to an equivalent NPDA.
        GNF: dict[str, list[list[str]]] — Non-terminal → list of RHSs as list of symbols
        """
        npda = GNFtoNPDAConvertor()

        # 1. Initial transition: from start → loop by pushing start symbol and stack bottom marker
        npda.add_transition('q_start', 'ε', 'Z', 'q_loop', start_symbol + 'Z')

        # 2. For each production A → aX1X2...Xn
        for A, productions in GNF.items():
            for prod in productions:
                if not prod:
                    continue  # GNF shouldn't have ε-productions
                a = prod[0]  # terminal
                Xs = prod[1:]  # variables
                to_push = ''.join((Xs)) if Xs else 'ε'
                npda.add_transition('q_loop', a, A, 'q_loop', to_push)

        # 3. Accept: when only bottom-of-stack marker remains
        npda.add_transition('q_loop', 'ε', 'Z', 'q_accept', 'Z')

        return npda