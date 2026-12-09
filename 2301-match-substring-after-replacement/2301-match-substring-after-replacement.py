class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = defaultdict(str)  # allowed[c]: what c may be replaced with
        for old, new in mappings:
            allowed[old] += new
        return search(''.join(f'[{c}{allowed[c]}]' for c in sub), s) is not None