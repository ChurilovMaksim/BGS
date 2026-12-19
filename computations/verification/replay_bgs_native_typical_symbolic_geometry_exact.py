"""Finite admissible-word and protected-type invariance replay."""
from itertools import product


def require(condition):
    if not condition:
        raise ArithmeticError("protected-word replay")


def valid(bits):
    return not any(x == y == 1 for x,y in zip(bits,bits[1:]+bits[:1]))


def main():
    blocks = [tuple(x) for x in product((0,1), repeat=5)
              if all(x[j]+x[j+1] <= 1 for j in range(4))]
    anchors=(0,0,0)
    count=0
    nontrivial=0
    for a,b,c in product(blocks,repeat=3):
        if (a[:1],a[-1:]) != (c[:1],c[-1:]):
            continue
        x=a+anchors+b+anchors+c+anchors
        y=c+anchors+b+anchors+a+anchors
        require(valid(x) and valid(y))
        def protected(seq):
            return tuple((seq[j-1],seq[j],seq[j+4],seq[j+5]) for j in (0,8,16))
        require(protected(x)==protected(y))
        require(sorted((a,b,c))==sorted((c,b,a)))
        count+=1
        nontrivial+=x!=y
    require(nontrivial>0)
    print(f"Protected boundary and Hall occupation control: {count} legal flips, {nontrivial} distinct")


if __name__ == "__main__":
    main()
