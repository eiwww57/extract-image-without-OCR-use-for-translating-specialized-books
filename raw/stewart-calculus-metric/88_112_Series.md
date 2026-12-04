# 11.2 Series

part (a) to show that lim n l ` an −s2 . This gives the continued fraction expansion

s2 −1 1 1

2 1 1 2 1 ∙∙∙

99. The size of an undisturbed fish population has been modeled by the formula

pn11 − bpn a 1 pn

where pn is the fish population after n years and a and b are positive constants that depend on the species and its environment. Suppose that the population in year 0 is p0 . 0. (a) Show that if h pnj is convergent, then the only possible values for its limit are 0 and b 2 a. (b) Show that pn11 , sbyadpn . (c) Use part (b) to show that if a . b, then limn l ` pn −0; in other words, the population dies out. (d) Now assume that a , b. Show that if p 0 , b 2 a, then h pnj is increasing and 0 , pn , b 2 a. Also show that if p 0 . b 2 a, then h pnj is decreasing and pn . b 2 a. Deduce that if a , b, then limn l ` pn −b 2 a.­

A sequence that arises in ecology as a model for population growth is defined by the logistic difference equation pn11 −kpns1 2 pnd where pn measures the size of the population of the nth generation of a single species. To keep the numbers manageable, we take pn to be a fraction of the maximal size of the population, so 0 < pn < 1. Notice that the form of this equation is similar to the logistic differential equation in Section 9.4. The discrete model—with sequences instead of continuous functions—is preferable for modeling insect populations, where mating and death occur in a periodic fashion. An ecologist is interested in predicting the size of the population as time goes on, and asks these questions: Will it stabilize at a limiting value? Will it change in a cyclical fashion? Or will it exhibit random behavior? Write a program to compute the first n terms of this sequence starting with an initial popu­ lation p0, where 0 , p0 , 1. Use this program to do the following. 1. Calculate 20 or 30 terms of the sequence for p0 −1 2 and for two values of k such that 1 , k , 3. Graph each sequence. Do the sequences appear to converge? Repeat for a different value of p0 between 0 and 1. Does the limit depend on the choice of p0? Does it depend on the choice of k?

2. Calculate terms of the sequence for a value of k between 3 and 3.4 and plot them. What do you notice about the behavior of the terms?

3. Experiment with values of k between 3.4 and 3.5. What happens to the terms?

4. For values of k between 3.6 and 4, compute and plot at least 100 terms and comment on the behavior of the sequence. What happens if you change p0 by 0.001? This type of behavior is called chaotic and is exhibited by insect populations under certain conditions. DISCOVERY PROJECT LOGISTIC SEQUENCES

Series

Recall from Section 11.1 that Zeno, in one of his paradoxes, observed that in order for a man standing in a room to walk to a wall, he would first have to walk half the distance to the wall, then half the remaining distance ( 1 4 of the total), and then again half of what still 11.2

remains ( 1 8) , and so on (see Figure 1). Because this process can always be continued, Zeno argued that the man can never reach the wall.

1 2 1 4 1 2n . . . . . .

Of course, we know that the man can actually reach the wall, so this suggests that perhaps the total distance the man walks can be expressed as the sum of infinitely many smaller distances as follows:

1 −1 | 2 1 1 | 4 1 1 | 8 1 1 | 16 1 ∙ ∙ ∙1 1 2n 1 ∙ ∙ ∙

Zeno was arguing that it doesn’t make sense to add infinitely many numbers together. But there are other situations in which we implicitly use infinite sums. For instance, in decimal notation, the value of is

−3.14159 26535 89793 23846 26433 83279 50288 . . .

The convention behind our decimal notation is that this number can be written as the infinite sum

−3 1 1 10 1 4 10 2 1 1 10 3 1 5 10 4 1 9 10 5 1 2 10 6 1 6 107 1 5 10 8 1 ∙ ∙ ∙

We can’t literally add an infinite number of terms, but the more terms we add, the closer we get to the actual value of .

■ Infinite Series If we try to add the terms of an infinite sequence hanjn−1 ` we get an expression of the form

1 a1 1 a2 1 a3 1 ∙ ∙ ∙ 1 an 1 ∙ ∙ ∙

which is called an infinite series (or just a series) and is denoted by the symbol

o `

n−1 an or o an

In general, does it make sense to talk about the sum of infinitely many numbers? For example, it would be impossible to find a finite sum for the series

1 1 2 1 3 1 4 1 5 1 ∙∙∙1 n 1 ∙∙∙

because if we start adding the terms, then we get cumulative sums that grow increasingly larger. However, consider the series of distances from Zeno’s paradox:

1 | 2 1 1 | 4 1 1 | 8 1 1 | 16 1 1 | 32 1 1 | 64 1 ∙ ∙ ∙1 1 2n 1 ∙ ∙ ∙ FIGURE 1 At the nth stage, the man has walked a total distance of 1 | 2 1 1 | 4 1 1 | 8 1 ∙ ∙ ∙1 1 2n.

With the help of computers, researchers have found decimal approximations for accurate to tens of trillions of decimal places.

If we start adding the terms, and we keep track of the subtotals as we go, we get 1 2, 3 4 (the sum of the first two terms), 7 8 (first three terms), 15 16, 31 32, 63 64, and so on. The table in the margin shows that as we add more and more terms, these partial sums become closer and closer to 1. In fact, you can verify that the n th partial sum is given by 2n 2 1 2n −1 2 1 2n

and we can see that by adding sufficiently many terms of the series (making n sufficiently large), the partial sums can be made as close to 1 as we like. So it seems reasonable to say that the sum of this infinite series is 1 and to write

o `

n−1 1 | 2n −1 | 2 1 1 | 4 1 1 | 8 1 1 | 16 1 ∙ ∙ ∙1 1 2n 1 ∙ ∙ ∙−1

We use a similar idea to determine whether or not a general series an has a sum. We consider the partial sums s1 −a1

s2 −a1 1 a2

s3 −a1 1 a2 1 a3

s4 −a1 1 a2 1 a3 1 a4

and, in general, sn −a1 1 a2 1 a3 1 ∙∙∙1 an −o n

i−1 ai

These partial sums form a new sequence hsnj, which may or may not have a limit. If lim n l ` sn exists (as a finite number), then we call it the sum of the infinite series an.

2 Given a series o ` n−1 an −a1 1 a2 1 a3 1 ∙ ∙ ∙, let sn denote its n th partial sum: sn −o n

i−1 ai −a1 1 a2 1 ∙∙∙1 an

If the sequence hsnj is convergent and lim n l ` sn −s exists as a real number, then the series an is called convergent and we write

a1 1 a2 1 ∙ ∙ ∙1 an 1 ∙ ∙ ∙ − s or o `

n−1 an −s

The number s is called the sum of the series. If the sequence hsnj is divergent, then the series is called divergent.

Thus the sum of a series is the limit of the sequence of partial sums. So when we write o ` n−1 an −s, we mean that by adding sufficiently many terms of the series we can get as close as we like to the number s. Notice that

o `

n−1 an −lim n l ` o n

i−1 ai n Sum of first n terms

1 0.50000000 2 0.75000000 3 0.87500000 4 0.93750000 5 0.96875000 6 0.98437500 7 0.99218750 10 0.99902344 15 0.99996948 20 0.99999905 25 0.99999997

Compare with the improper integral y 1 f sxd dx −lim | ` | t l ` y | 1 fsxd dx | t

To find this integral we integrate from 1 to t and then let t l `. For a series, we sum from 1 to n and then let n l `. Definition

EXAMPLE 1 Suppose we know that the sum of the first n terms of the series o ` n−1 an is

sn −a1 1 a2 1 ∙∙∙1 an − 2n 3n 1 5 Then the sum of the series is the limit of the sequence hsnj:

o `

n−1 an −lim | n l ` sn −lim | n l ` 2n 3n 1 5 −lim n l ` 2 3 1 5 n −2 3 ■

In Example 1 we were given an expression for the sum of the first n terms. In the following example we will find an expression for the n th partial sum.

EXAMPLE 2 Show that the series o `

n−1 1 nsn 1 1d is convergent, and find its sum. SOLUTION We use the definition of a convergent series and compute the partial sums.

sn −o n

i−1 1 isi 1 1d − 1 1 2 1 1 2 3 1 1 3 4 1 ∙∙∙1 1 nsn 1 1d We can simplify this expression if we use the partial fraction decomposition

1 isi 1 1d −1 i 2 1 i 1 1

(see Section 7.4). Thus we have

sn −o n

i−1 1 isi 1 1d −o n

i−1 S 1 i 2 1 i 1 1D −S1 2 1 2D 1S 1 2 2 1 3D 1S 1 3 2 1 4D 1 ∙∙∙1S 1 n 2 1 n 1 1D −1 2 1 n 1 1

and so | nl` sn −lim | lim nl` S1 2 1 n 1 1D −1 2 0 −1 Therefore the given series is convergent and

o `

n−1 1 nsn 1 1d −1 ■

0 1

an n sn Notice that the terms cancel in pairs. This is an example of a telescoping sum: because of all the cancellations, the sum collapses (like a pirate’s collapsing telescope) into just two terms.

Figure 2 illustrates Example 2 by showing the graphs of the sequence of terms an −1y[nsn 1 1d] and the sequence hsnj of partial sums. Notice that an l 0 and sn l 1. See Exer­ cises 82 and 83 for two geometric interpretations of Example 2.

FIGURE 2

■ Sum of a Geometric Series An important example of an infinite series is the geometric series

a 1 ar 1 ar 2 1 ar 3 1 ∙ | ∙ | ∙1 ar n21 1 ∙ | ∙ | ∙−o `

n−1 ar n21 a ± 0

Each term is obtained from the preceding one by multiplying it by the common ratio r. (The series that arises from Zeno’s paradox is the special case where a −1 2 and r −1 2 .) If r −1, then sn −a 1 a 1 ∙ ∙ ∙1 a −na l 6`. Since lim n l ` sn doesn’t exist, the geometric series diverges in this case. If r ± 1, we have sn − a 1 ar 1 ar 2 1 ∙ | ∙ | ∙1 ar n21

and rsn − ar 1 ar 2 1 ∙ | ∙ | ∙1 ar n21 1 ar n

Subtracting these equations, we get

sn 2 rsn −a 2 ar n

3 sn −as1 2 r nd 1 2 r

If 21 , r , 1, we know from (11.1.9) that r n l 0 as n l `, so

lim n l ` sn −lim n l ` as1 2 r nd 1 2 r − a 1 2 r 2 a 1 2 r lim n l ` r n − a 1 2 r Thus when |r| , 1 the geometric series is convergent and its sum is ays1 2 rd. If r < 21 or r . 1, the sequence hr nj is divergent by (11.1.9) and so, by Equation 3, lim n l ` sn does not exist. Therefore the geometric series diverges in those cases. We summarize these results as follows.

4 The geometric series

o `

n−1 ar n21 −a 1 ar 1 ar 2 1 ∙ ∙ ∙

is convergent if |r| , 1 and its sum is o `

n−1 ar n21 − a 1 2 r |r| , 1 If |r| > 1, the geometric series is divergent. In words: the sum of a convergent geometric series is first term 1 2 common ratio

EXAMPLE 3 Find the sum of the geometric series 5 2 10 | 3 1 20 | 9 2 40 | 27 1 ∙ | ∙ | ∙ SOLUTION The first term is a −5 and the common ratio is r −22 3. Since |r| −2 3 , 1, the series is convergent by (4) and its sum is 5 1 2 (22 3) −5 5 3 −3 ■ Figure 3 provides a geometric demonstration of the formula for the sum of a geometric series. If the triangles are constructed as shown and s is the sum of the series, then, by similar triangles, s a − a a 2 ar so s − a 1 2 r

a a

a ar a-ar ar ar@ ar#

ar@

s

FIGURE 3

What do we really mean when we say that the sum of the series in Example 3 is 3? Of course, we can’t literally add an infinite number of terms, one by one. But, according to Def­i­ni­tion 2, the total sum is the limit of the sequence of partial sums. So, by taking the sum of sufficiently many terms, we can get as close as we like to the number 3. The table shows the first 10 partial sums sn and the graph in Figure 4 shows how the sequence of partial sums approaches 3.

FIGURE 4 0 n sn

20 3

EXAMPLE 4 Is the series o `

n−1 22n312n convergent or divergent?

SOLUTION Let’s rewrite the nth term of the series in the form ar n21:

o `

n−1 22n312n −o `

n−1 s2 2dn 32sn21d −o `

n−1 4n 3n21 −o `

n−1 4( 4 | 3) | n21

We recognize this series as a geometric series with a −4 and r −4 3. Since r . 1, the series diverges by (4). ■

EXAMPLE 5 A drug is administered to a patient at the same time every day. Suppose the concentration of the drug is Cn (measured in mgymL) after the injection on the nth day. Before the injection the next day, only 30% of the drug remains in the bloodstream and the daily dose raises the concentration by 0.2 mgymL. (a) Find the concentration just after the third injection. (b) What is the concentration just after the nth dose? (c) What is the limiting concentration?

SOLUTION (a) Just before the daily dose of medication is administered, the concentration is reduced to 30% of the preceding day’s concentration, that is, 0.3Cn. With the new dose, the concentration is increased by 0.2 mgymL and so Cn11 −0.2 1 0.3Cn Starting with C0 −0 and putting n −0, 1, 2 into this equation, we get C1 −0.2 1 0.3C0 −0.2 C2 −0.2 1 0.3C1 −0.2 1 0.2s0.3d −0.26 C3 −0.2 1 0.3C2 −0.2 1 0.2s0.3d 1 0.2s0.3d2 −0.278 The concentration after three days is 0.278 mgymL. n sn

1 5.000000 2 1.666667 3 3.888889 4 2.407407 5 3.395062 6 2.736626 7 3.175583 8 2.882945 9 3.078037 10 2.947975

Another way to identify a and r is to write out the first few terms: 4 1 16 | 3 1 64 | 9 1 ∙∙∙

(b) After the nth dose the concentration is Cn −0.2 1 0.2s0.3d 1 0.2s0.3d2 1 . . . 1 0.2s0.3dn21

This is a finite geometric series with a −0.2 and r −0.3, so by Formula 3 we have

Cn −0.2 f1 2 s0.3dng 1 2 0.3 −2 7 f1 2 s0.3dng mgymL

(c) Because 0.3 , 1, we know that limnl` s0.3dn −0. So the limiting concentration is

lim nl` Cn −lim nl` 2 | 7 f1 2 s0.3dng −2 | 7 s1 2 0d −2 7 mgymL ■

EXAMPLE 6 Write the number 2.317 −2.3171717. . . as a ratio of integers. SOLUTION 2.3171717. . . −2.3 1 17 | 103 1 17 | 105 1 17 107 1 ∙∙∙

After the first term we have a geometric series with a −17y103 and r −1y102. Therefore

2.317 −2.3 1 17 103

1 2 1 102 −2.3 1 17 1000 99 100

−23 | 10 1 17 | 990 −1147 495 ■

EXAMPLE 7 Find the sum of the series o `

n−0 x n, where |x| , 1. SOLUTION Notice that this series starts with n −0 and so the first term is x 0 −1. (With series, we adopt the convention that x 0 −1 even when x −0.) Thus

o `

n−0 x n −1 1 x 1 x 2 1 x 3 1 x 4 1 ∙ ∙ ∙

This is a geometric series with a −1 and r −x. Since |r| −|x| , 1, it converges and (4) gives

5 o `

n−0 x n − 1 1 2 x ■

■ Test for Divergence Recall that a series is divergent if its sequence of partial sums is a divergent sequence.

EXAMPLE 8 Show that the harmonic series

o `

n−1 1 | n −1 1 1 | 2 1 1 | 3 1 1 4 1 ∙∙∙

is divergent.

SOLUTION For this particular series it’s convenient to consider the partial sums s2, s4, s8, s16, s32, . . . and show that they become large.

s2 −1 1 1 2

s4 −1 1 1 | 2 1 ( 1 | 3 1 1 | 4) . 1 1 1 | 2 1 ( 1 | 4 1 1 | 4) −1 1 2 2

s8 −1 1 1 | 2 1 ( 1 | 3 1 1 | 4) 1 ( 1 | 5 1 1 | 6 1 1 | 7 1 1 | 8) . 1 1 1 | 2 1 ( 1 | 4 1 1 | 4) 1 ( 1 | 8 1 1 | 8 1 1 | 8 1 1 | 8)

−1 1 1 | 2 1 1 | 2 1 1 | 2 −1 1 3 2

s16 −1 1 1 | 2 1 ( 1 | 3 1 1 | 4) 1 ( 1 | 5 1 ∙∙∙1 1 | 8) 1 ( 1 | 9 1 ∙∙∙1 1 | 16) . 1 1 1 | 2 1 ( 1 | 4 1 1 | 4) 1 ( 1 | 8 1 ∙∙∙1 1 | 8) 1 ( 1 | 16 1 ∙∙∙1 1 | 16)

−1 1 1 | 2 1 1 | 2 1 1 | 2 1 1 | 2 −1 1 4 2

Similarly, s32 . 1 1 5 | 2 , s64 . 1 1 6 | 2 , and in general s2n . 1 1 n 2 This shows that s2n l ` as n l ` and so hsnj is divergent. Therefore the harmonic series diverges. ■

6 Theorem If the series o `

n−1 an is convergent, then lim n l ` an −0.

PROOF Let sn −a1 1 a2 1 ∙∙∙1 an. Then an −sn 2 sn21. Since an is convergent, the sequence hsnj is convergent. Let lim n l ` sn −s. Since n 2 1 l ` as n l `, we also have lim n l ` sn21 −s. Therefore

n l ` an −lim | lim | n l `ssn 2 sn21d −lim | n l ` sn 2 lim | n l ` sn21 −s 2 s −0 | ■

NOTE With any series an we associate two sequences: the sequence hsnj of its partial sums and the sequence hanj of its terms. If an is convergent, then the limit of the sequence hsnj is s (the sum of the series) and, as Theorem 6 asserts, the limit of the sequence hanj is 0.

WARNING The converse of Theorem 6 is not true in general. If lim n l ` an −0, we cannot conclude that an is convergent. Observe that for the harmonic series 1yn we have an −1yn l 0 as n l `, but we showed in Example 8 that 1yn is divergent.

7 Test for Divergence If lim nl` an does not exist or if lim nl` an ± 0, then the series o `

n−1 an is divergent. The method used in Example 8 for showing that the harmonic series diverges was developed by the French scholar Nicole Oresme (1323–1382).

The Test for Divergence follows from Theorem 6 because, if the series is not divergent, then it is convergent, and so lim n l ` an −0.

EXAMPLE 9 Show that the series o `

n−1 n 2 5n 2 1 4 diverges. SOLUTION

nl` an −lim | lim | nl` n 2 5n 2 1 4 −lim nl` 1 5 1 4yn 2 −1 5 ± 0 So the series diverges by the Test for Divergence. ■

NOTE If we find that lim n l ` an ± 0, we know that an is divergent. If we find that lim n l ` an −0, this fact tells us nothing about the convergence or divergence of an. Remember the warning given after Theorem 6: if lim n l ` an −0, the series an might converge or it might diverge.

■ Properties of Convergent Series The following properties of convergent series follow from the corresponding Limit Laws for Sequences in Section 11.1.

8 Theorem If an and bn are convergent series, then so are the series can (where c is a constant), san 1 bnd, and san 2 bnd, and

(i) o `

n−1 can −c o `

n−1 an

(ii) o `

n−1 san 1 bnd −o `

n−1 an 1 o `

n−1 bn

(iii) o `

n−1 san 2 bnd −o `

n−1 an 2 o `

n−1 bn

We prove part (ii); the other parts are left as exercises.

PROOF OF PART (ii) Let

sn −o n

i−1 ai s −o `

n−1 an tn −o n

i−1 bi t −o `

n−1 bn

The nth partial sum for the series osan 1 bnd is

un −o n

i−1 sai 1 bid

and, using Equation 5.2.10, we have

lim n l ` un −lim n l ` o n

i−1 sai 1 bid −lim n l ` So n

i−1 ai 1 o n

i−1 biD −lim n l ` o n

i−1 ai 1 lim n l ` o n

i−1 bi

−lim | n l ` sn 1 lim | n l ` tn −s 1 t

Therefore o san 1 bnd is convergent and its sum is

o `

n−1 san 1 bnd −s 1 t −o `

n−1 an 1 o `

n−1 bn ■

EXAMPLE 10 Find the sum of the series o `

n−1 S 3 nsn 1 1d 1 1 2nD. SOLUTION The series 1y2n is a geometric series with a −1 2 and r −1 2, so

o `

n−1 1 2n − 1 2 1 2 1 2 −1

In Example 2 we found that

o `

n−1 1 nsn 1 1d −1 So, by Theorem 8, the given series is convergent and

o `

n−1 S 3 nsn 1 1d 1 1 2nD −3 o `

n−1 nsn 1 1d 1 o | 1 | `

n−1 1 2n

−3 1 1 1 −4 ■

NOTE A finite number of terms doesn’t affect the convergence or divergence of a series. For instance, suppose that we were able to show that the series

o `

n−4 n n3 1 1 is convergent. Since

o `

n−1 n3 1 1 −1 | n | 2 1 2 | 9 1 3 | 28 1 o | `

n−4 n n3 1 1

it follows that the entire series o ` n−1 nysn3 1 1d is convergent. Similarly, if it is known that the series ` n−N11 an converges, then the full series

o `

n−1 an −o N

n−1 an 1 o `

n−N11 an

is also convergent.

11.2 Exercises

1. (a) What is the difference between a sequence and a series? (b) What is a convergent series? What is a divergent series? 2. Explain what it means to say that o ` n−1 an −5. 3–4 Calculate the sum of the series o ` n−1 an whose partial sums are given. 3. sn −2 2 3s0.8dn 4. sn −n 2 2 1 4n 2 1 1 5–10 Calculate the first eight terms of the sequence of partial sums correct to four decimal places. Does it appear that the series is convergent or divergent?

5. o `

n−1 1 n3 6. o `

n−1 1 s 3 n

7. o `

n−1 sin n 8. o `

n−1 s21dnn

9. o `

n−1 1 n4 1 n2 10. o `

n−1 s21dn21 n!

11–14 Find at least 10 partial sums of the series. Graph both the sequence of terms and the sequence of partial sums on the same screen. Does it appear that the series is convergent or divergent? If it is convergent, find the sum. If it is divergent, explain why.

11. o `

n−1 6 s23dn 12. o `

n−1 cos n

13. o `

n−1 n sn 2 1 4 14. o `

n−1 7 n11 10 n

15. Let an − 2n 3n 1 1. (a) Determine whether hanj is convergent. (b) Determine whether ` n−1 an is convergent.

16. (a) Explain the difference between

o n

i−1 ai and o n

j−1 aj

(b) Explain the difference between

o n

i−1 ai and o n

i−1 aj

17–22 Determine whether the series is convergent or divergent by expressing sn as a telescoping sum (as in Ex­am­ple 2). If it is convergent, find its sum.

17. o ` n−1S 1 n 1 2 2 1 nD 18. o `

n−4 S 1 sn 2 1 sn 1 1 D 19. o `

n−1 3 nsn 1 3d 20. o `

n−1 ln n n 1 1

21. o `

n−1 (e 1yn 2 e1ysn11d) 22. o `

n−2 1 n3 2 n

23–32 Determine whether the geometric series is convergent or divergent. If it is convergent, find its sum. 23. 3 2 4 1 16 | 3 2 64 | 9 1 ∙∙∙ | 24. 4 1 3 1 9 | 4 1 27 | 16 1 ∙ ∙ ∙

25. 10 2 2 1 0.4 2 0.08 1 ∙ ∙ ∙

26. 2 1 0.5 1 0.125 1 0.03125 1 ∙∙∙

27. o `

n−1 12s0.73dn21 28. o `

n−1 5 n

29. o `

n−1 s23dn21 4 n 30. o `

n−0 3n11 s22d n

31. o `

n−1 e 2n 6 n21 32. o `

n−1 6 2 2n21 3n ; 33–50 Determine whether the series is convergent or divergent. If it is convergent, find its sum. 33. 1 | 3 1 1 | 6 1 1 | 9 1 1 | 12 1 1 15 1 ∙∙∙

34. 1 | 2 1 2 | 3 1 3 | 4 1 4 | 5 1 5 | 6 1 6 7 1 ∙∙∙

35. 2 5 1 4 25 1 8 125 1 16 625 1 32 3125 1 ∙∙∙

36. 1 | 3 1 2 | 9 1 1 | 27 1 2 81 1 1 243 1 2 729 1 ∙∙∙

37. o `

n−1 2 1 n 1 2 2n 38. o `

k−1 k2 k 2 2 2k 1 5

39. o `

n−1 3n1142n 40. o `

n−1 fs20.2dn 1 s0.6dn21g

41. o `

n−1 1 4 1 e2n 42. o `

n−1 2 n 1 4 n e n

43. o `

k−1 ssin 100dk 44. o `

n−1 1 1 1 ( 2 | 3) | n

45. o `

n−1 lnS n2 1 1 2n2 1 1D 46. o `

k−0 (s2 ) 2k

47. o `

n−1 arctan n 48. o `

n−1 S 3 5 n 1 2 nD 49. o `

n−1 S 1 e n 1 1 nsn 1 1dD 50. o `

n−1 e n n2

51. Let x −0.99999 . . . . (a) Do you think that x , 1 or x −1? (b) Sum a geometric series to find the value of x. (c) How many decimal representations does the number 1 have? (d) Which numbers have more than one decimal representation?

52. A sequence of terms is defined by

a1 −1 an −s5 2 ndan21

Calculate o ` n−1 an.

53–58 Express the number as a ratio of integers. 53. 0.8 −0.8888 . . .

54. 0.46 −0.46464646 . . .

55. 2.516 −2.516516516 . . .

73. A patient takes 150 mg of a drug at the same time every day. It is known that the body eliminates 95% of the drug in 24 hours. (a) What quantity of the drug is in the body after the third tablet? After the nth tablet? (b) What quantity of the drug remains in the body in the long run?

74. After injection of a dose D of insulin, the concentration of insulin in a patient’s system decays exponentially and so it can be written as De2at, where t represents time in hours and a is a positive constant. (a) If a dose D is injected every T hours, write an expression for the sum of the residual concentrations just before the sn 1 1dst injection. (b) Determine the limiting pre-injection concentration. (c) If the concentration of insulin must always remain at or above a critical value C, determine a minimal dosage D in terms of C, a, and T.

75. When money is spent on goods and services, those who receive the money also spend some of it. The people receiving some of the twice-spent money will spend some of that, and so on. Economists call this chain reaction the multiplier effect. In a hypothetical isolated community, the local government begins the process by spending D dollars. Suppose that each recipient of spent money spends 100c% and saves 100s% of the money that he or she receives. The val­ues c and s are called the marginal propensity to consume and the marginal propensity to save and, of course, c 1 s −1. (a) Let Sn be the total spending that has been generated after n transactions. Find an equation for Sn. (b) Show that limn l ` Sn −kD, where k −1ys. The number k is called the multiplier. What is the multiplier if the marginal propensity to consume is 80%? Note: The federal government uses this principle to justify deficit spending. Banks use this principle to justify lend­ing a large percentage of the money that they receive in deposits.

76. A certain ball has the property that each time it falls from a height h onto a hard, level surface, it rebounds to a height rh, where 0 , r , 1. Suppose that the ball is dropped from an initial height of H meters. (a) Assuming that the ball continues to bounce indefinitely, find the total distance that it travels. (b) Calculate the total time that the ball travels. (Use the fact that the ball falls 1 2tt 2 meters in t seconds.) (c) Suppose that each time the ball strikes the surface with velocity v it rebounds with velocity 2kv, where 0 , k , 1. How long will it take for the ball to come to rest?

77. Find the value of c if o `

n−2 s1 1 cd2n −2.

78. Find the value of c such that o `

n−0 e nc −10 . 56. 10.135 −10.135353535 . . .

57. 1.234567 58. 5.71358

59–66 Find the values of x for which the series converges. Find the sum of the series for those values of x.

59. o `

n−1 s25dnx n 60. o `

n−1 sx 1 2dn

61. o `

n−0 sx 2 2dn 3n 62. o `

n−0 s24dnsx 2 5dn

63. o `

n−0 2n x n 64. o `

n−0 x n 2n

65. o `

n−0 e nx 66. o `

n−0 sin nx 3n

67–68 Use the partial fraction command on a computer algebra system to find a convenient expression for the partial sum, and then use this expression to find the sum of the series. Check your answer by using the CAS to sum the series directly.

67. o `

n−1 3n2 1 3n 1 1 sn2 1 nd3 68. o `

n−3 1 n5 2 5n3 1 4n

69. If the nth partial sum of a series ` n−1 an is

sn −n 2 1 n 1 1

find an and ` n−1 an.

70. If the nth partial sum of a series ` n−1 an is sn −3 2 n22n, find an and ` n−1 an.

71. A doctor prescribes a 100-mg antibiotic tablet to be taken every eight hours. It is known that the body eliminates 75% of the drug in eight hours. (a) How much of the drug is in the body just after the second tablet is taken? After the third tablet? (b) If Qn is the quantity of the antibiotic in the body just after the nth tablet is taken, find an equation that expresses Qn11 in terms of Qn. (c) What quantity of the antibiotic remains in the body in the long run?

72. A patient is injected with a drug every 12 hours. Immediately before each injection the concentration of the drug has been reduced by 90% and the new dose increases the concentration by 1.5 mgyL. (a) What is the concentration after three doses? (b) If Cn is the concentration after the nth dose, find a formula for Cn as a function of n. (c) What is the limiting value of the concentration?

79–81 The Harmonic Series Diverges In Example 8 we proved that the harmonic series diverges. Here we outline additional methods of proving this fact. In each case, assume that the series converges with sum S, and show that this assumption leads to a contradiction. 79. S −S1 1 1 2D 1S 1 3 1 1 4D 1S 1 5 1 1 6D 1 ∙∙∙ .S 1 2 1 1 2D 1S 1 4 1 1 4D 1S 1 6 1 1 6D 1 ∙∙∙−S 80. S −1 1S 1 | 2 1 1 | 3 1 1 4D 1S 1 | 5 1 1 | 6 1 1 7D 1 S 1 | 8 1 1 | 9 1 1 10D 1 ∙∙∙. 1 1 3 3 1 3 6 1 3 9 1 ∙∙∙−1 1 S

Hint: First show that 1 n 2 1 1 1 n 1 1 . 2 n. 81. e11s1y2d1s1y3d1∙∙∙1s1ynd −e1 ? e1y2 ? e1y3 ? ∙∙∙? e1yn .S1 1 1DS1 1 1 | 2DS1 1 1 | 3D∙∙∙S1 1 1 | nD −n 1 1 Hint: First show that e x . 1 1 x .

82. Graph the curves y −x n, 0 < x < 1, for n −0, 1, 2, 3, 4, . . . on a common screen. By finding the areas between successive curves, give a geometric demonstration of the fact, shown in Example 2, that

o `

n−1 1 nsn 1 1d −1

83. The figure shows two circles C and D of radius 1 that touch at P. The line T is a common tangent line; C1 is the circle that touches C, D, and T; C2 is the circle that touches C, D, and C1; C3 is the circle that touches C, D, and C2. This procedure can be continued indefinitely and produces an infinite sequence of circles hCnj. Find an expression for the diameter of Cn and thus provide another geometric demonstration of Example 2.

1 1 P C£ C™

C¡ D

T C

84. A right triangle ABC is given with /A − and | AC| −b. CD is drawn perpendicular to AB, DE is drawn perpendicu- ; lar to BC, EF AB, and this process is continued indefi­ nitely, as shown in the figure. Find the total length of all the perpendiculars | CD| 1 | DE| 1 | EF| 1 | FG| 1 ∙∙∙ in terms of b and . A

B | G | E | C F H D ¨

b

85. What is wrong with the following calculation?

0 −0 1 0 1 0 1 ∙∙∙ −s1 2 1d 1 s1 2 1d 1 s1 2 1d 1 ∙∙∙ −1 2 1 1 1 2 1 1 1 2 1 1 ∙∙∙ −1 1 s21 1 1d 1 s21 1 1d 1 s21 1 1d 1 ∙∙∙ −1 1 0 1 0 1 0 1 ∙∙∙−1 (Guido Ubaldus thought that this proved the existence of God because “something has been created out of nothing.”) 86. Suppose that o ` n−1 an san ± 0d is known to be a convergent series. Prove that o ` n−1 1yan is a divergent series. 87. (a) Prove part (i) of Theorem 8. (b) Prove part (iii) of Theorem 8. 88. If an is divergent and c ± 0, show that can is divergent. 89. If an is convergent and bn is divergent, show that the series san 1 bnd is divergent. [Hint: Argue by contradiction.] 90. If an and bn are both divergent, is san 1 bnd necessarily divergent? 91. Suppose that a series an has positive terms and its partial sums sn satisfy the inequality sn < 1000 for all n. Explain why an must be convergent. 92. The Fibonacci sequence was defined in Section 11.1 by the equations f1 −1, f2 −1, fn −fn21 1 fn22 n > 3 Show that each of the following statements is true.

(a) 1 fn21 fn11 − 1 fn21 fn 2 1 fn fn11

(b) o `

n−2 1 fn21 fn11 −1 (c) o `

n−2 fn fn21 fn11 −2

93. The Cantor set, named after the German mathematician Georg Cantor (1845–1918), is constructed as follows. We
