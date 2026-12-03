# First disagreement under iterated tortoise sorting

[Original question / 原题](https://arxiv.org/html/2604.25811v2#S7)

Proof notes for John M. Campbell and Narad Rampersad, 2 December 2026.

Section 7 of *Subword enumeration up to stack-sorting equivalence* asks how to evaluate the first-disagreement thresholds for the paperfolding and Thue–Morse words and asks about extensions to Sturmian words. We use the authors' convention: the threshold is the **last length before the first disagreement**. [Article, definitions and questions](https://doi.org/10.46298/dmtcs.18117)

## A threshold lemma

Let x be a recurrent infinite binary word containing both letters. Let H(n) be the largest number of ones in any length-n factor. Write T for tortoise sorting and B(k) for the threshold in the question. For every positive k,

    B(k) = min { n : H(n) >= k+1 }.

On a binary word T moves the first one to the end, leaving the order of the other letters intact. This follows directly from the binary-word formula for T in the cited article. Thus T iterated k times produces a sorted word exactly when at most k ones occur before the last zero; words without zeros are already sorted.

Let m be the minimum in the formula. Before the last zero of any factor of length at most m there are at most k ones, since its prefix there has length at most m−1. Thus the number of images equals the number of distinct one-counts at every such length.

Every length-m factor containing at least k+1 ones contains exactly k+1 and begins and ends with a one: otherwise its prefix or suffix of length m−1 would contain too many. Start with an occurrence of such a factor after a zero, with some further zero to its right; recurrence supplies an occurrence with both properties. While the next letter is a one, slide the window one step right. It loses a one and gains a one, so it still attains the maximum. This yields a factor U0 with U of length m attaining the maximum. Starting again and sliding left across preceding ones yields a factor 0V with V attaining the same maximum. Both longer words contain k+1 ones. The k-fold image of U0 is unsorted because of its final zero. The image of 0V is sorted because V ends in a one. T preserves the one-count, so splitting this one class strictly increases the total number of images at length m+1. This proves the lemma.

## Thue–Morse

For the Thue–Morse word t, B(k)=2k for every k>=1. Every factor of length 2k−1 consists of k−1 aligned complementary pairs and one additional bit, so it has at most k ones. To attain k+1 ones in length 2k choose r with t(r)=0 and t(r+k)=1. Such an r can be chosen explicitly. Let s be the number of ones in the binary expansion of k−1. Choose d with 2^d>k and d congruent to s modulo 2, and put r=2^d−k. Then r is the d-bit complement of k−1 and its digit-sum parity is zero, whereas t(r+k)=t(2^d)=1. The length-2k factor starting at position 2r+1 (zero-based) consists of an initial one, k−1 complementary pairs, and a final one. The lemma applies. All first differences of B are therefore two.

## Ordinary paperfolding

Use the paperfolding word and bit convention of the article. Let R(n) denote its abelian complexity, the number of different one-counts among length-n factors. Sliding a window changes its count by at most one, and the paperfolding language is closed under reversal followed by complementation. The least and greatest one-counts therefore add to n and all intervening counts occur. Thus 2H(n)=n+R(n)−1. The word is recurrent: for any fixed finite window, a sufficiently large power-of-two shift preserves the odd parts modulo four of all its indices. The lemma gives an exact evaluation

    B(k) = min { n>=1 : n+R(n)>=2k+3 }.

R(1)=2. Madill and Rampersad's Theorem 2 evaluates R in logarithmic time by reducing its argument. For completeness, for nonnegative j and positive left-hand argument, use the following identities (use R(1) directly).

    R(4j)       = R(2j)
    R(4j+2)     = R(2j+1)+1
    R(16j+1)    = R(8j+1)
    R(16j+s)    = R(2j+1)+2      for s in {3,7,9,13}
    R(16j+5)    = R(4j+1)+2
    R(16j+11)   = R(4j+3)+2
    R(16j+15)   = R(2j+2)+1.

The predicate in the minimum is monotone because H is monotone. Bisection on [1,2k+1] thus gives an exact algorithm with O(log²(k+1)) arithmetic operations. The upper endpoint suffices since H(n)>=ceil(n/2). The first fifteen values are 2,3,5,6,9,10,11,14,17,18,19,21,22,25,27, agreeing with section 7. There is also an effective description of the unit first differences: enumerate n>=2 for which R(n)−R(n−1)=R(n+1)−R(n)=1 and keep k=(n+R(n)−3)/2 when k>=1. Indeed each increment of H is zero or one; two consecutive increases are exactly two successive thresholds a unit apart. [Madill and Rampersad, Theorem 2](https://arxiv.org/pdf/1208.2856)

The size of the error in the leading term can be determined sharply. Put E(k)=2k−B(k). At n=B(k), H(n)=k+1 and hence E(k)=R(n)−3. Madill and Rampersad prove R(n)>=3 for n>=2 and R(n)<=ceil(log_2 n)+2. These bounds imply 0<=E(k)<=log_2 k+O(1). At n_i, the first occurrence of R(n_i)=i+1, their Proposition 3 gives n_i=(2^i+1)/3 for odd i and (2^i+2)/3 for even i. Since R changes by one, H rises at n_i. Taking k=H(n_i)−1 yields E(k)=i−2 and log_2 k=i+O(1). Conversely take k=2^(r−1)+1. Since R(2^r)=3 for r>=1, H(2^r)=k, forcing B(k)>2^r and E(k)<=1. In particular,

    liminf E(k)/log_2 k = 0,      limsup E(k)/log_2 k = 1.

[Growth and first occurrences in the cited paper, Proposition 3](https://arxiv.org/pdf/1208.2856#page=11)


AI-assisted research note for independent review.

## Reproduce

- `python verify.py`
