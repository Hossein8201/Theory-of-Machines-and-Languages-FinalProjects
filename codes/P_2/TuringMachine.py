from collections import deque

class NTM:
    def __init__(self, tape_string):
        self.init_tape = ['_'] + list(tape_string) + ['_']
        self.transitions = self.get_transitions()
        self.start_state = 'q0'
        self.accept_state = 'q_accept'
        self.reject_state = 'q_reject'

    def get_transitions(self):
        # (state, symbol): [(next_state, write_symbol, move)]
        return {
            # Start: mark first unprocessed a as X or b as Y
            ('q0', 'a'): [('q1', 'X', 'R')],
            ('q0', 'b'): [('q2', 'Y', 'R')],
            ('q0', '_'): [('q_accept', '_', 'S')],

            # Move right to the end to identify the middle of the string
            ('q1', 'a'): [('q1', 'a', 'R'), ('q5', '#', 'L')],
            ('q1', 'b'): [('q1', 'b', 'R')],
            ('q1', '_'): [('q_reject', '_', 'S')],

            # Move right to the end to identify the middle of the string
            ('q2', 'a'): [('q2', 'a', 'R')],
            ('q2', 'b'): [('q2', 'b', 'R'), ('q5', '#', 'L')],
            ('q2', '_'): [('q_reject', '_', 'S')],
            
            # Go back to start
            ('q5', 'a'): [('q5', 'a', 'L')],
            ('q5', 'b'): [('q5', 'b', 'L')],
            ('q5', 'X'): [('q5', 'X', 'L')],
            ('q5', 'Y'): [('q5', 'Y', 'L')],
            ('q5', '#'): [('q5', '#', 'L')],
            ('q5', '_'): [('q6', '_', 'R')],
            
            # Match for 'a' or 'b'
            ('q6', 'a'): [('q7', 'X', 'R')],
            ('q6', 'b'): [('q8', 'Y', 'R')],
            ('q6', 'X'): [('q6', 'X', 'R')],
            ('q6', 'Y'): [('q6', 'Y', 'R')],
            ('q6', '#'): [('q6', '#', 'R')],
            ('q6', '_'): [('q_accept', '_', 'S')],
            
            # Move right to the end to find match for '#'
            ('q7', 'a'): [('q7', 'a', 'R')],
            ('q7', 'b'): [('q7', 'b', 'R')],
            ('q7', 'X'): [('q_reject', 'X', 'S')],
            ('q7', 'Y'): [('q_reject', 'Y', 'S')],
            ('q7', '#'): [('q3', '#', 'R')],
            ('q7', '_'): [('q_reject', '_', 'S')],

            # Move right to the end to find match for '#'
            ('q8', 'a'): [('q8', 'a', 'R')],
            ('q8', 'b'): [('q8', 'b', 'R')],
            ('q8', 'X'): [('q_reject', 'X', 'S')],
            ('q8', 'Y'): [('q_reject', 'Y', 'S')],
            ('q8', '#'): [('q4', '#', 'R')],
            ('q8', '_'): [('q_reject', '_', 'S')],

            # Match for 'a' → expect 'a', mark as X
            ('q3', 'a'): [('q5', 'X', 'L')],
            ('q3', 'b'): [('q_reject', 'b', 'S')],
            ('q3', 'X'): [('q3', 'X', 'R')],
            ('q3', 'Y'): [('q3', 'Y', 'R')],
            ('q3', '_'): [('q_reject', '_', 'S')],

            # Match for 'b' → expect 'b', mark as Y
            ('q4', 'b'): [('q5', 'Y', 'L')],
            ('q4', 'a'): [('q_reject', 'a', 'S')],
            ('q4', 'X'): [('q4', 'X', 'R')],
            ('q4', 'Y'): [('q4', 'Y', 'R')],
            ('q4', '_'): [('q_reject', '_', 'S')],
        }

    def simulate(self):
        # Each config: (tape, head, state)
        initial_config = (self.init_tape, 1, self.start_state)
        queue = deque([initial_config])
        visited = set()

        while queue:
            tape, head, state = queue.popleft()
            config_id = (tuple(tape), head, state)

            if config_id in visited:
                continue
            visited.add(config_id)

            if state == self.accept_state:
                return True
            if state == self.reject_state:
                continue

            symbol = tape[head] if 0 <= head < len(tape) else '_'
            transitions = self.transitions.get((state, symbol), [])

            for (next_state, write_symbol, move) in transitions:
                new_tape = tape.copy()
                if 0 <= head < len(new_tape):
                    new_tape[head] = write_symbol
                new_head = head + (1 if move == 'R' else -1 if move == 'L' else 0)
                new_head = max(0, new_head)
                queue.append((new_tape, new_head, next_state))
        return False

# Test strings
test_strings = [
    "", "a", "aa", "ab", "abab", "abba", "aabaaaba", "abbbab", "abbaabba", "aaaa"
]

for s in test_strings:
    machine = NTM(s)
    result = machine.simulate()
    print(f"{s or 'ε':10} => {'ACCEPTED' if result else 'REJECTED'}")