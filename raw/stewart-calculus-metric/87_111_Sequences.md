# 11.1 Sequences

Sequences

Many concepts in calculus involve lists of numbers that result from applying a process in stages. For example, if we use Newton’s method (Section 4.8) to approximate the zero of a function, we generate a list or sequence of numbers. If we compute average rates of change of a function over smaller and smaller intervals in order to approximate an instantaneous rate of change (as in Section 2.7), we also generate a sequence of numbers. In the fifth century bc the Greek philosopher Zeno of Elea posed four problems, now known as Zeno’s paradoxes, that were intended to challenge some of the ideas concerning space and time that were held in his day. In one of his paradoxes, Zeno argued that a man standing in a room could never walk to a wall because he would first have to walk half the distance to the wall, then half the remaining distance, and then again half of what still remains, continuing in this way indefinitely (see Figure 1). The distances that the man walks at each stage form a sequence:

1 | 2 , 1 | 4 , 1 | 8 , 1 | 16 , 1 | 32 , . . . , 1 2n , . . .

1 2 1 4 1 2n . . . . . .

■ Infinite Sequences An infinite sequence, or just a sequence, can be thought of as a list of numbers written in a definite order: a1, a2, a3, a4, . . . , an, . . .

The number a1 is called the first term, a2 is the second term, and in general an is the n th term. We will deal exclusively with infinite sequences and so each term an will have a successor an11. Notice that for every positive integer n there is a corresponding number an and so a sequence can be defined as a function f whose domain is the set of positive integers. But we usually write an instead of the function notation fsnd for the value of the function at the number n.

NOTATION The sequence {a1, a2, a3, . . .} is also denoted by hanj or hanj n−1 `

Unless otherwise stated, we assume that n starts at 1.

EXAMPLE 1 Some sequences can be defined by giving a formula for the nth term. (a) At the beginning of the section we described a sequence of distances walked by a man in a room. The following are three equivalent descriptions of this sequence: H 1 2nJ an −1 2n H 1 | 2 , 1 | 4 , 1 | 8 , 1 | 16 , 1 | 32 , . . . , 1 2n , . . .J In the third description we have written out the first few terms of the sequence: a1 −1y21, a2 −1y22, and so on. 11.1

FIGURE 1 At the n th stage the man walks a distance 1y2n.

(b) The definition H n n 1 1J n−2 ` indicates that the formula for the n th term is

an − n n 1 1 and we start the sequence with n −2: H 2 | 3 , 3 | 4 , 4 | 5 , 5 6 , . . .J (c) The sequence hs3 , s4 | , s5 | , s6 , . . .j can be described by hsn 1 2 jn−1 ` if we start with n −1. Equivalently, we could start with n −3 and write hsn jn−3 ` or an −sn , n > 3. (d) The definition Hs21dn sn 11d 3n J n−0 ` generates the sequence H 1 | 1 , 2 2 | 3 , 3 | 9 , 2 4 | 27 , 5 81 , . . .J Here the first term corresponds to n −0 and the s21dn factor in the definition creates terms that alternate between positive and negative. ■

EXAMPLE 2 Find a formula for the general term an of the sequence H 3 | 5 , 2 4 | 25 , 5 | 125 , 2 6 625 , 7 3125 , . . .J assuming that the pattern of the first few terms continues.

SOLUTION We are given that

a 1 −3 5 a 2 −2 4 25 a 3 − 5 125 a 4 −2 6 625 a 5 − 7 3125

Notice that the numerators of these fractions start with 3 and increase by 1 whenever we go to the next term. The second term has numerator 4, the third term has numerator 5; in general, the nth term will have numerator n 1 2. The denominators are the powers of 5, so an has denominator 5 n. The signs of the terms are alternately positive and negative, so we need to multiply by a power of 21, as in Example 1(d). Here we want a1 to be positive and so we use s21d n21 or s21d n11. Therefore

an −s21d n21 n 1 2 5 n ■

EXAMPLE 3 Here are some sequences that don’t have a simple defining equation. (a) The sequence hpnj, where pn is the population of the world as of January 1 in the year n. (b) If we let an be the digit in the nth decimal place of the number e, then hanj is a sequence whose first few terms are h7, 1, 8, 2, 8, 1, 8, 2, 8, 4, 5, . . .j (c) The Fibonacci sequence h fnj is defined recursively by the conditions f1 −1 f2 −1 fn −fn21 1 fn22 n > 3

Each term is the sum of the two preceding terms. The first few terms are h1, 1, 2, 3, 5, 8, 13, 21, . . .j This sequence arose when the 13th-century Italian mathematician known as Fibonacci solved a problem concerning the breeding of rabbits (see Exercise 89). ■

■ The Limit of a Sequence A sequence can be pictured either by plotting its terms on a number line or by plotting its graph. Figures 2 and 3 illustrate these representations for the sequence H n n 1 1J −H 1 | 2, 2 | 3, 3 | 4 , 4 5, . . .J Since a sequence hanj n−1 ` is a function whose domain is the set of positive integers, its graph consists of discrete points with coordinates s1, a1d s2, a2d s3, a3d . . . sn, and . . . From Figure 2 or Figure 3 it appears that the terms of the sequence an −nysn 1 1d are approaching 1 as n becomes large. In fact, the difference

1 2 n n 1 1 − 1 n 1 1

can be made as small as we like by taking n sufficiently large. We indicate this by writing

lim n l ` n n 1 1 −1

In general, the notation | n l ` an −L | lim

means that the terms of the sequence hanj approach L as n becomes large. Notice that the following definition of the limit of a sequence is very similar to the definition of a limit of a function at infinity given in Section 2.6.

1

lim n l ` an −L or an l L as n l `

if we can make the terms an as close to L as we like by taking n sufficiently large. If limn l ` an exists, we say the sequence converges (or is convergent). Otherwise, we say the sequence diverges (or is divergent).

Figure 4 illustrates Definition 1 by showing the graphs of two convergent sequences that have the limit L.

0 n an

L

0 n an

L

1 2 3 4 1 2 3 4 0 | 1 | 1 2 a¡ a™a£ a¢

FIGURE 2

0 n an

1 1

2 3 4 5 6 7 7 8 a¶=

FIGURE 3

FIGURE 4 Graphs of two convergent sequences with lim n l ` an −L Intuitive Definition of a Limit of a Sequence A sequence hanj has the limit L and we write

A more precise version of Definition 1 is as follows.

2 limit L and we write lim n l ` an −L or an l L as n l ` if for every « . 0 there is a corresponding integer N such that if n . N then |an 2 L| , « Compare this definition with Definition 2.6.7.

Definition 2 is illustrated by Figure 5, in which the terms a1, a2, a3, . . . are plotted on a number line. No matter how small an interval sL 2 «, L 1 «d is chosen, there exists an N such that all terms of the sequence from aN11 onward must lie in that interval.

0 | L-∑ | L | L+∑ a¡ | a£ | a™ | aˆ | aN+1 aN+2 | a˜ | aß | a∞ | a¢ | a¶

Another illustration of Definition 2 is given in Figure 6. The points on the graph of hanj must lie between the horizontal lines y −L 1 « and y −L 2 « if n . N. This picture must be valid no matter how small « is chosen, but usually a smaller « requires a larger N.

2 0 n y

1 3 4 L y=L+∑

N y=L-∑

A sequence diverges if its terms do not approach a single number. Figure 7 illustrates two different ways in which a sequence can diverge.

0 n an

1 2 3 4 0 n an

1 2 3 4 0 n an

1 2 3 4 0 n an

1 2 3 4

(a) (b)

The sequence graphed in Figure 7(a) diverges because it oscillates between two different numbers and does not approach a single value as n l `. In the graph in part (b), an increases without bound as n becomes larger. We write limnl` an −` to indicate the FIGURE 5

FIGURE 6

FIGURE 7 Graphs of two divergent sequences Precise Definition of a Limit of a Sequence A sequence hanj has the

particular way that this sequence diverges, and we say that the sequence diverges to `. The following precise definition is similar to Definition 2.6.9.

3

if n . N then an . M

An analogous definition applies for lim n l ` an −2`.

■ Properties of Convergent Sequences If you compare Definition 2 with Definition 2.6.7, you will see that the only difference between limn l ` an −L and limx l ` fsxd −L is that n is required to be an integer. Thus we have the following theorem, which is illustrated by Figure 8.

4 Theorem If limx l ` fsxd −L and fsnd −an when n is an integer, then limn l ` an −L .

2 0 x y

1 3 4 L y=ƒ

For instance, since we know that limx l ` s1yx rd −0 when r . 0 (Theorem 2.6.5), it follows from Theorem 4 that

5 lim n l ` 1 n r −0 if r . 0

The Limit Laws given in Section 2.3 also hold for the limits of sequences and their proofs are similar.

Limit Laws for Sequences Suppose that hanj and hbnj are convergent sequences and c is a constant. Then 1. lim | n l ` san 1 bnd −lim | n l ` an 1 lim | n l ` bn

2. lim | n l ` san 2 bnd −lim | n l ` an 2 lim | n l ` bn

3. lim | n l ` can −c lim | n l ` an

4. lim | n l ` sanbnd −lim | n l ` an lim | n l ` bn

5. lim n l ` an bn − lim n l ` an lim n l ` bn if lim n l ` bn ± 0 Sum Law

Difference Law

Constant Multiple Law

Product Law

Quotient Law FIGURE 8 Precise Definition of an Infinite Limit The notation limn l ` an −` meansthat for every positive number M there is an integer N such that

Another useful property of sequences is the following Power Law, which you are asked to prove in Exercise 94.

lim n l ` an p −Flim n l `anG p if p . 0 and an . 0 Power Law

The Squeeze Theorem can also be adapted for sequences as follows (see Figure 9).

If an < bn < cn for n > n0 and lim Squeeze Theorem for | n l ` an −lim | n l `cn −L , then lim | n l ` bn −L . Sequences

0 n cn

an bn

Another useful fact about limits of sequences is given by the following theorem; the proof is left as Exercise 93.

6 Theorem If lim n l `|an| −0, then lim n l ` an −0.

EXAMPLE 4 Find lim n l ` n n 1 1. SOLUTION The method is similar to the one we used in Section 2.6: divide numerator and denominator by the highest power of n that occurs in the denominator and then use the Limit Laws for Sequences.

lim nl ` n n 1 1 −lim nl ` 1 1 1 1 n − lim nl ` 1

lim nl ` 1 1 lim nl ` 1 n

− 1 1 1 0 −1

Here we used Equation 5 with r −1. ■

EXAMPLE 5 Is the sequence an − n s10 1 n convergent or divergent? FIGURE 9 The sequence hbnj is squeezed between the sequences hanj and hcnj.

In general, for any constant c lim n l ` c −c

This shows that the guess we made earlier from Figures 2 and 3 was correct.

SOLUTION As in Example 4, we divide numerator and denominator by n :

lim nl ` n s10 1 n − lim nl ` 1 Î 10 n 2 1 1 n −`

since the numerator is constant and the denominator (which is positive) approaches 0. So hanj is divergent. ■

EXAMPLE 6 Calculate lim n l ` ln n n . SOLUTION Notice that both numerator and denominator approach infinity as n l `. We can’t apply l’Hospital’s Rule directly because it applies not to sequences but to functions of a real variable. However, we can apply l’Hospital’s Rule to the related function fsxd −sln xdyx and obtain

lim x l ` ln x x −lim x l ` 1yx 1 −0

Therefore, by Theorem 4, we have

lim n l ` ln n n −0 ■

EXAMPLE 7 Determine whether the sequence an −s21dn is convergent or divergent. SOLUTION If we write out the terms of the sequence, we obtain h21, 1, 21, 1, 21, 1, 21, . . .j The graph of this sequence is shown in Figure 10. Since the terms oscillate between 1 and 21 infinitely often, an does not approach any number. Thus lim n l ` s21dn does not exist; that is, the sequence hs21dnj is divergent. ■

EXAMPLE 8 Evaluate lim n l ` s21dn n if it exists.

SOLUTION We first calculate the limit of the absolute value:

lim n l ` Z s21dn n Z −lim n l ` 1 n −0

Therefore, by Theorem 6,

lim n l ` s21dn n −0

The sequence is graphed in Figure 11. ■

The following theorem says that if we apply a continuous function to the terms of a convergent sequence, the result is also convergent. The proof is given in Appendix F.

7 Theorem If lim n l ` an −L and the function f is continuous at L , then lim n l ` fsand −fsLd 0 n an

1 1

2 | 3 | 4 _1

FIGURE 10 The sequence hs21dnj

0 n an

1 1

_1 FIGURE 11 The sequence H s21dn n J

EXAMPLE 9 Find lim n l ` sin n . SOLUTION Because the sine function is continuous at 0, Theorem 7 enables us to write

lim n l ` sin n −sin lim n l ` n −sin 0 −0 ■

EXAMPLE 10 Discuss the convergence of the sequence an −n!yn n, where n! −1 2 3 ∙∙∙ n. SOLUTION Both numerator and denominator approach infinity as n l ` but here we have no corresponding function for use with l’Hospital’s Rule (x! is not defined when x is not an integer). Let’s write out a few terms to get a feeling for what happens to an as n gets large:

a1 −1 a2 −1 2 2 2 a3 −1 2 3 3 3 3

8 an −1 2 3 ∙∙∙ n n n n ∙∙∙ n

It appears from these expressions and the graph in Figure 12 that the terms are decreasing and perhaps approach 0. To confirm this, observe from Equation 8 that

an −1 n S 2 3 ∙∙∙ n n n ∙∙∙ nD Notice that the expression in parentheses is at most 1 because the numerator is less than (or equal to) the denominator. So

0 , an < 1 n

We know that 1yn l 0 as n l `. Therefore an l 0 as n l ` by the Squeeze Theorem. ■

EXAMPLE 11 For what values of r is the sequence hr nj convergent? SOLUTION We know from Section 2.6 and the graphs of the exponential functions in Section 1.4 that lim x l ` b x −` for b . 1 and lim x l ` b x −0 for 0 , b , 1. Therefore, putting b −r and using Theorem 4, we have

lim n l ` r n −H ` 0 if r . 1 if 0 , r , 1

It is obvious that

lim n l ` 1n −1 and lim n l ` 0 n −0

If 21 , r , 0, then 0 , |r| , 1, so lim n l ` |r n| −lim | n l ` |r| | n −0 0 n an

1 1

FIGURE 12 The sequence hn!yn nj

and therefore lim n l ` r n −0 by Theorem 6. If r < 21, then hr nj diverges as in Example 7. Figure 13 shows the graphs for various values of r. (The case r −21 is shown in Figure 10.)

r>1

r=1

0<r<1 0

r<_1 _1<r<0

0 n an

1 1 n an

1 1

 ■

The results of Example 11 are summarized for future use as follows.

9 The sequence hr nj is convergent if 21 , r < 1 and divergent for all other values of r.

lim n l ` r n −H 0 1 if 21 , r , 1 if r −1

■ Monotonic and Bounded Sequences Sequences for which the terms always increase (or always decrease) play a special role in the study of sequences.

10

EXAMPLE 12 The sequence H 3 n 1 5J is decreasing because an − 3 n 1 5 . 3 n 1 6 − 3 sn 1 1d 1 5 −an11

for all n > 1. ■

EXAMPLE 13 Show that the sequence an − n n2 1 1 is decreasing.

SOLUTION 1 We must show that an . an11, that is,

n n2 1 1 . n 1 1 sn 1 1d2 1 1 FIGURE 13 The sequence an −r n

In Example 12, 3ysn 1 6d is smaller than 3ysn 1 5d because its denominator is larger. Definition A sequence hanj is called increasing if an , an11 for all n > 1, that is, a1 , a2 , a3 , ∙∙∙. It is called decreasing if an . an11 for all n > 1.A sequence is called monotonic if it is either increasing or decreasing.

This inequality is equivalent to the one we get by cross-multiplication:

n n2 1 1 . n 1 1 sn 1 1d2 1 1 &? nfsn 1 1d2 1 1g . sn 1 1dsn2 1 1d &? n3 1 2n2 1 2n . n3 1 n2 1 n 1 1 &? n2 1 n . 1 Since n > 1, we know that the inequality n2 1 n . 1 is true. Therefore an . an11 and so hanj is decreasing.

SOLUTION 2 Consider the function fsxd − x x 2 1 1 : f9sxd −x 2 1 1 2 x ? 2x sx 2 1 1d2 − 1 2 x 2 sx 2 1 1d2 , 0 whenever x 2 . 1 Thus f is decreasing on s1, `d and so fsnd . fsn 1 1d. Therefore hanj is decreasing. ■

11

For instance, the sequence an −n is bounded below san . 0d but not above. The sequence an −nysn 1 1d is bounded because 0 , an , 1 for all n. We know that not every bounded sequence is convergent [for instance, the sequence an −s21dn satisfies 21 < an < 1 but is divergent from Example 7] and not every monotonic sequence is convergent san −n l `d. But if a sequence is both bounded and monotonic, then it must be convergent. This fact is proved as Theorem 12, but intuitively you can understand why it is true by looking at Figure 14. If hanj is increasing and an < M for all n, then the terms are forced to crowd together and approach some number L.

0 | 2 | n an

1 3 L M

12 Monotonic Sequence Theorem Every bounded, monotonic sequence is convergent. In particular, a sequence that is increasing and bounded above converges, and a sequence that is decreasing and bounded below converges. FIGURE 14 Definition A sequence hanj is bounded above if there is a number M such that an < M for all n > 1 A sequence is bounded below if there is a number m such that

m < an for all n > 1 If a sequence is bounded above and below, then it is called a bounded sequence.

The proof of Theorem 12 is based on the Completeness Axiom for the set R of real numbers, which says that if S is a nonempty set of real numbers that has an upper bound M (x < M for all x in S ), then S has a least upper bound b. (This means that b is an upper bound for S, but if M is any other upper bound, then b < M.) The Completeness Axiom is an expression of the fact that there is no gap or hole in the real number line.

PROOF OF THEOREM 12 Suppose hanj is an increasing sequence. Since hanj is bounded, the set S −han | n > 1j has an upper bound. By the Completeness Axiom it has a least upper bound L. Given « . 0, L 2 « is not an upper bound for S (since L is the least upper bound). Therefore

aN . L 2 « for some integer N

But the sequence is increasing so an > aN for every n . N. Thus if n . N, we have

an . L 2 «

so 0 < L 2 an , «

since an < L. Thus |L 2 an| , « whenever n . N so lim n l ` an −L. A similar proof (using the greatest lower bound) holds if hanj is decreasing. ■

EXAMPLE 14 Investigate the sequence hanj defined by the recurrence relation

a1 −2 an11 −1 2san 1 6d for n −1, 2, 3, . . .

SOLUTION We begin by computing the first several terms:

a1 −2 | a2 −1 | 2s2 1 6d −4 | a3 −1 | 2s4 1 6d −5

a4 −1 | 2s5 1 6d −5.5 | a5 −5.75 | a6 −5.875

a7 −5.9375 | a8 −5.96875 | a9 −5.984375

These initial terms suggest that the sequence is increasing and the terms are approaching 6. To confirm that the sequence is increasing, we use mathematical induction to show that an11 . an for all n > 1. This is true for n −1 because a2 −4 . a1. If we assume that it is true for n −k, then we have

ak11 . ak

so ak11 1 6 . ak 1 6

and | 1 | 2sak11 1 6d . 1 | 2sak 1 6d

Thus ak12 . ak11

We have deduced that an11 . an is true for n −k 1 1. Therefore the inequality is true for all n by induction. Next we verify that hanj is bounded by showing that an , 6 for all n. (Since the sequence is increasing, we already know that it has a lower bound: an > a1 −2 for Mathematical induction is often used in dealing with recursive sequences. See Principles of Problem Solving following Chapter 1 for a discussion of the Principle of Mathematical Induction.

all n.) We know that a1 , 6, so the assertion is true for n −1. Suppose it is true for n −k. Then ak , 6

so ak 1 6 , 12

and | 1 | 2sak 1 6d , 1 | 2s12d −6

Thus ak11 , 6

This shows, by mathematical induction, that an , 6 for all n. Since the sequence hanj is increasing and bounded, Theorem 12 guarantees that it has a limit. The theorem doesn’t tell us what the value of the limit is. But now that we know L −limn l ` an exists, we can use the given recurrence relation to write

n l `an11 −lim | lim | n l ` 1 | 2san 1 6d −1 2 a lim n l ` an 1 6b −1 2sL 1 6d

Since an l L, it follows that an11 l L too (as n l `, n 1 1 l ` also). So we have

L −1 2sL 1 6d

Solving this equation for L, we get L −6, as we predicted. ■ A proof of this fact is requested in Exercise 76.

11.1 EXERCISES

1. (a) What is a sequence? (b) What does it mean to say that limn l ` an −8? (c) What does it mean to say that limn l ` an −`? 2. (a) What is a convergent sequence? Give two examples. (b) What is a divergent sequence? Give two examples. 3–16 List the first five terms of the sequence.

3. an −n3 2 1 4. an − 1 3n 1 1

5. h2n 1 nj ` n−2 6. H n2 2 1 n2 1 1J `

n−3 7. an −s21dn21 n2 8. an −s21dn 4n 9. an − cos n 10. an −1 1 s21dn

11. an − s22dn sn 1 1d! 12. an −2n 1 1 n! 1 1 13. a1 −1, an11 −2an 1 1 14. a1 −6, an11 −an n

15. a1 −2, an11 − an 1 1 an 16. a1 −2, a2 −1, an11 −an 2 an21 17–22 Find a formula for the general term an of the sequence, assuming that the pattern of the first few terms continues. 17. 51 2, 1 | 4, 1 | 6, 1 | 8, 1 10, . . .6 18. 5 4, 21, 1 4, 2 1 16, 1 64, . . .6 19. 523, 2, 24 3, 8 9, 216 27, . . .6 20. h5, 8, 11, 14, 17, . . .j 21. 5 1 2, 2 4 | 3, 9 | 4, 2 16 | 5 , 25 6 , . . .6 22. h1, 0, 21, 0, 1, 0, 21, 0, . . .j

23–26 Calculate, to four decimal places, the first ten terms of the sequence and use them to plot the graph of the sequence by hand. Does the sequence appear to have a limit? If so, calculate it. If not, explain why.

23. an − 3n 1 1 6n 24. an −2 1 s21dn n

25. an −1 1 (2 1 | 2) | n 26. an −1 1 10 n 9 n

27– 62 Determine whether the sequence converges or diverges. If it converges, find the limit.

27. an − 5 n 1 2 28. an −5sn 1 2

29. an −4n2 2 3n 2n2 1 1 30. an −4n2 2 3n 2n 1 1

31. an − n4 n3 2 2n 32. an −2 1 s0.86dn

33. an −3n72n 34. an − 3sn sn 1 2

35. an −e21ysn 36. an − 4n 1 1 9 n 37. an −Î 1 1 4n2 1 1 n2 38. an −cosS n n 1 1D 39. an − n2 sn3 1 4n 40. an −e2nysn12d

41. an −s21dn 2sn 42. an −s21dn11n n 1 sn 43. H s2n 2 1d! s2n 1 1d!J 44. H ln n lns2ndJ 45. {sin n} 46. an −tan21n n 47. hn2e 2nj 48. an −lnsn 1 1d 2 ln n 49. an −cos2n 2n 50. an −s n 2113n

51. an −n sins1ynd 52. an −22n cos n 53. an −S1 1 2 nD n 54. an −n1yn

55. an −lns2n2 1 1d 2 lnsn2 1 1d 56. an −sln nd2 n 57. an −arctansln nd 58. an −n 2 sn 1 1 sn 1 3 59. h0, 1, 0, 0, 1, 0, 0, 0, 1, ...j 60. 51 1, 1 | 3, 1 | 2, 1 | 4, 1 | 3, 1 | 5, 1 | 4, 1 6, ...6 61. an −n! 2n 62. an −s23dn n!

63–69 Use a graph of the sequence to decide whether the sequence is convergent or divergent. If the sequence is convergent, guess the value of the limit from the graph and then prove your guess.

63. an −s21dn n n 1 1 64. an −sin n n 65. an −arctanS n2 n2 1 4D 66. an −s n 3n 1 5n ; 67. an −n2 cos n 1 1 n2 68. an −1 3 5 ∙∙∙ s2n 2 1d n! 69. an −1 3 5 ∙∙∙ s2n 2 1d s2ndn

70. (a) Determine whether the sequence defined as follows is convergent or divergent: a1 −1 an11 −4 2 an for n > 1 (b) What happens if the first term is a1 −2 ? 71. If $1000 is invested at 6% interest, compounded annually, then after n years the investment is worth an −1000s1.06dn dollars. (a) Find the first five terms of the sequence hanj. (b) Is the sequence convergent or divergent? Explain.

72. If you deposit $100 at the end of every month into an account that pays 3% interest per year compounded monthly, the amount of interest accumulated after n months is given by the sequence In −100S 1.0025n 2 1 0.0025 2 nD (a) Find the first six terms of the sequence. (b) How much interest will you have earned after two years? 73. A fish farmer has 5000 catfish in his pond. The number of catfish increases by 8% per month and the farmer harvests 300 catfish per month. (a) Show that the catfish population Pn after n months is given recursively by Pn −1.08Pn21 2 300 P0 −5000 (b) Find the number of catfish in the pond after six months. 74. Find the first 40 terms of the sequence defined by an11 −H 1 2an 3an 1 1 if an is an even number if an is an odd number

and a1 −11. Do the same if a1 −25. Make a conjecture about this type of sequence. 75. For what values of r is the sequence hnr nj convergent? 76. (a) If hanj is convergent, show that n l ` an11 −lim | lim | n l ` an

(b) A sequence hanj is defined by a1 −1 and an11 −1ys1 1 and for n > 1. Assuming that hanj is convergent, find its limit. 77. Suppose you know that hanj is a decreasing sequence and all its terms lie between the numbers 5 and 8. Explain why

(b) Use a graph of the sequence in part (a) to find the smallest values of N that correspond to « −0.1 and « −0.001 in Definition 2. 92. Use Definition 2 directly to prove that lim n l ` r n −0 when | r| , 1. 93. Prove Theorem 6. [Hint: Use either Definition 2 or the Squeeze Theorem.]

94. Use Theorem 7 to prove the Power Law:

n l ` a p | lim | n −f lim n l ` ang p if p . 0 and an . 0

95. Prove that if limn l ` an −0 and hbnj is bounded, then limn l ` sanbnd −0.

96. Let an −s1 1 1yndn. (a) Show that if 0 < a , b, then b n11 2 a n11 b 2 a , sn 1 1db n

(b) Deduce that b nfsn 1 1da 2 nbg , a n11. (c) Use a −1 1 1ysn 1 1d and b −1 1 1yn in part (b) to show that hanj is increasing. (d) Use a −1 and b −1 1 1ys2nd in part (b) to show that a2n , 4. (e) Use parts (c) and (d) to show that an , 4 for all n. (f) Use Theorem 12 to show that lim n l ` s1 1 1yndn exists. (The limit is e. See Equation 3.6.6.)

97. Let a and b be positive numbers with a . b. Let a1 be their arithmetic mean and b1 their geometric mean:

a1 −a 1 b 2 b1 −sab

Repeat this process so that, in general,

an11 −an 1 bn 2 bn11 −sanbn

(a) Use mathematical induction to show that

an . an11 . bn11 . bn (b) Deduce that both hanj and hbnj are convergent. (c) Show that limn l ` an −limn l ` bn. Gauss called the common value of these limits the arithmetic-geometric mean of the numbers a and b.

98. (a) Show that if lim n l ` a2n −L and lim n l ` a2n11 −L, then hanj is convergent and lim n l ` an −L. (b) If a1 −1 and

an11 −1 1 1 1 1 an

find the first eight terms of the sequence hanj. Then use the sequence has a limit. What can you say about the value of the limit? 78–84 Determine whether the sequence is increasing, decreasing, or not monotonic. Is the sequence bounded? 78. an −cos n

79. an − 1 2n 1 3 80. an −1 2 n 2 1 n

81. an −ns21dn 82. an −2 1 s21dn n 83. an −3 2 2ne2n 84. an −n3 2 3n 1 3

85. Find the limit of the sequence 5s2 , s2s2 | , s2s2s2 | , . . .6 86. A sequence hanj is given by a1 −s2 , an11 −s2 1 an . (a) By induction or otherwise, show that hanj is increasing and bounded above by 3. Apply the Monotonic Sequence Theorem to show that limn l ` an exists. (b) Find limn l ` an . 87. Show that the sequence defined by a1 −1 an11 −3 2 1 an is increasing and an , 3 for all n. Deduce that hanj is convergent and find its limit. 88. Show that the sequence defined by

a1 −2 an11 − 1 3 2 an satisfies 0 , an < 2 and is decreasing. Deduce that the sequence is convergent and find its limit. 89. (a) Fibonacci posed the following problem: Suppose that rabbits live forever and that every month each pair produces a new pair which becomes productive at age 2 months. If we start with one newborn pair, how many pairs of rabbits will we have in the nth month? Show that the answer is fn , where h fnj is the Fibonacci sequence defined in Example 3(c). (b) Let an −fn11yfn and show that an21 −1 1 1yan22 . Assuming that hanj is convergent, find its limit. 90. (a) Let a1 −a, a2 −f sad, a3 −f sa2d −f s f sadd, . . . , an11 −f sand, where f is a continuous function. If limn l ` an −L, show that f sLd −L . (b) Illustrate part (a) by taking f sxd −cos x, a −1, and estimating the value of L to five decimal places. 91. (a) Use a graph to guess the value of the limit

lim n l ` n5 n! ;
