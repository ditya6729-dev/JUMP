"""Experimental candidate prioritization; no external dependencies."""
import json
import math
import sys

FIELDS = ('fit', 'utility', 'feasibility', 'novelty', 'uncertainty', 'cost')

def rank(candidates):
    result = []
    for c in candidates:
        if not isinstance(c['name'], str) or type(c['violates_constraints']) is not bool:
            raise ValueError('Invalid name or constraint flag')
        for f in FIELDS:
            v = c[f]
            if type(v) not in (int, float) or not math.isfinite(v) or not 0 <= v <= 1:
                raise ValueError(f'{f} must be a finite number in [0,1]')
        if c['violates_constraints']:
            continue
        score = .30*c['fit'] + .30*c['utility'] + .25*c['feasibility'] + .15*c['novelty'] - .20*c['uncertainty'] - .15*c['cost']
        result.append({'name': c['name'], 'score': round(score, 8)})
    return sorted(result, key=lambda c: (-c['score'], c['name']))

if __name__ == '__main__':
    print(json.dumps(rank(json.load(sys.stdin)), indent=2))
