# 11.5 Alternating Series and Absolute Convergence

diverges. [Hint: Use Formula 1.5.10 sx r −er ln x d and the fact that ln x , sx for x > 1.] 48. (a) Suppose that an and bn are series with positive terms and bn is convergent. Prove that if

lim n l ` an bn −0

then an is also convergent. (b) Use part (a) to show that the series converges.

(i) o `

n−1 ln n n3 (ii) o ` n−1S1 2 cos 1 n2D 49. (a) Suppose that an and bn are series with positive terms and bn is divergent. Prove that if

lim n l ` an bn −`

then an is also divergent. (b) Use part (a) to show that the series diverges.

(i) o `

n−2 1 ln n (ii) o `

n−1 ln n n

50. Give an example of a pair of series an and bn with positive terms where lim n l ` sanybnd −0 and bn diverges, but an converges. (Compare with Exercise 48.)

51. Show that if an . 0 and lim n l ` nan ± 0, then an is divergent.

52. Show that if an . 0 and an is convergent, then lns1 1 and is convergent.

53. If an is a convergent series with positive terms, is it true that sinsand is also convergent?

54. Prove that if an > 0 and an converges, then an2 also converges.

55. Let an and bn be series with positive terms. Is each of the following statements true or false? If the statement is false, give an example that disproves the statement. (a) If an and bn are divergent, then an bn is divergent. (b) If an converges and bn diverges, then an bn diverges. (c) If an and bn are convergent, then an bn is convergent. 25. o `

n−1 s1 1 n 2 1 n 26. o `

n−3 n 1 2 sn 1 1d 3

27. o `

n−1 5 1 2n s1 1 n2d2 28. o `

n−1 n 1 3n n 1 2n

29. o `

n−1 e n 1 1 ne n 1 1 30. o `

n−2 1 nsn2 2 1

31. o `

n−1 2 1 sin n n2 32. o `

n−1 n2 1 cos2n n3

33. o `

n−1 S1 1 1 nD 2 e2n 34. o `

n−1 e 1yn n

35. o `

n−1 1 n! 36. o `

n−1 n! n n

37. o `

n−1 sinS 1 nD 38. o `

n−1 sin2S 1 nD 39. o `

n−1 1 n tan 1 n 40. o `

n−1 1 n 111yn

41–44 Use the sum of the first 10 terms to approximate the sum of the series. Estimate the error.

41. o `

n−1 1 5 1 n5 42. o `

n−1 e1yn n4

43. o `

n−1 52n cos2n 44. o `

n−1 1 3n 1 4n

45. The meaning of the decimal representation of a number 0.d1d2d3 . . . (where the digit di is one of the numbers 0, 1, 2, . . . , 9) is that

0.d1d2d3d4 . . . −d1 | 10 1 d2 | 102 1 d3 | 103 1 d4 104 1 ∙∙∙

Show that this series converges for all choices of d1, d2, . . . . 46. For what values of p does the series o ` n−2 1y sn p ln nd converge? 47. Show that o `

n−2 1 sln ndln ln n

Alternating Series and Absolute Convergence

The convergence tests that we have looked at so far apply only to series with positive terms. In this section and the next we learn how to deal with series whose terms are not necessarily positive. Of particular importance are alternating series, whose terms alternate in sign. 11.5

■ Alternating Series An alternating series is a series whose terms are alternately positive and negative. Here are two examples:

1 2 1 | 2 1 1 | 3 2 1 | 4 1 1 | 5 2 1 6 1 ∙ ∙ ∙−o `

n−1 s21dn21 1 n

2 1 | 2 1 2 | 3 2 3 | 4 1 4 | 5 2 5 | 6 1 6 7 2 ∙ ∙ ∙−o `

n−1 s21dn n n 1 1

We see from these examples that the n th term of an alternating series is of the form

an −s21dn21bn or an −s21dnbn where bn is a positive number. (In fact, bn −|a n|.) The following test says that if the terms of an alternating series decrease toward 0 in absolute value, then the series converges.

Alternating Series Test If the alternating series

o `

n−1 s21dn21bn −b1 2 b2 1 b3 2 b4 1 b5 2 b6 1 ∙ ∙ ∙ sbn . 0d

satisfies the conditions (i) bn11 < bn for all n (ii) lim n l `bn −0

then the series is convergent.

Before giving the proof let’s look at Figure 1, which gives a picture of the idea behind the proof. We first plot s1 −b1 on a number line. To find s2 we subtract b2 , so s2 is to the left of s1. Then to find s3 we add b3, so s3 is to the right of s2. But, since b3 , b2 , s3 is to the left of s1. Continuing in this manner, we see that the partial sums oscillate back and forth. Since bn l 0, the successive steps are becoming smaller and smaller. The even partial sums s2 , s4 , s6 , . . . are increasing and the odd partial sums s1 , s3 , s5 , . . . are decreasing. Thus it seems plausible that both are converging to some number s, which is the sum of the series. Therefore we consider the even and odd partial sums separately in the following proof.

0 | s™ | s¢ | sß | s | s∞ | s£ | s¡ b¡ -b™ +b£ -b¢ +b∞ -bß FIGURE 1

PROOF OF THE ALTERNATING SERIES TEST We first consider the even partial sums:

s2 −b1 2 b2 > 0 since b2 < b1 s4 −s2 1 sb3 2 b4d > s2 since b4 < b3

In general s2n −s2n22 1 sb2n21 2 b2nd > s2n22 since b2n < b2n21

Thus 0 < s2 < s4 < s6 < ∙ ∙ ∙< s2n < ∙ ∙ ∙ But we can also write

s2n −b1 2 sb2 2 b3d 2 sb4 2 b5d 2 ∙ ∙ ∙2 sb2n22 2 b2n21d 2 b2n Every term in parentheses is positive, so s2n < b1 for all n. Therefore the sequence hs2nj of even partial sums is increasing and bounded above. It is therefore convergent by the Monotonic Sequence Theorem. Let’s call its limit s, that is,

lim n l ` s2n −s

Now we compute the limit of the odd partial sums:

nl` s2n11 −lim | lim | nl` ss2n 1 b2n11d

−lim | nl` s2n 1 lim | nl` b2n11

−s 1 0 [by condition (ii)]

−s

Since both the even and odd partial sums converge to s, we have lim n l ` sn −s [see Exercise 11.1.98(a)] and so the series is convergent. ■

EXAMPLE 1 The alternating harmonic series

1 2 1 | 2 1 1 | 3 2 1 4 1 ∙ ∙ ∙−o `

n−1 s21dn21 n

satisfies the conditions

(i) bn11 , bn because 1 n 1 1 , 1 n

(ii) lim nl` bn −lim nl` 1 n −0

so the series is convergent by the Alternating Series Test. ■

EXAMPLE 2 The series o `

n−1 s21dn 3n 4n 2 1 is alternating, but

n l ` bn −lim | lim | n l ` 3n 4n 2 1 −lim n l ` 3 4 2 1 n −3 4 Figure 2 illustrates Example 1 by show­ing the graphs of the terms an −s21dn21yn and the partial sums sn. Notice how the values of sn zigzag across the limiting value, which appears to be about 0.7. In fact, it can be proved that the exact sum of the series is ln 2 < 0.693 (see Exercise 50).

0 n 1

an sn

FIGURE 2

so condition (ii) is not satisfied. Thus the Alternating Series Test doesn’t apply. Instead, we look at the limit of the n th term of the series:

lim n l ` an −lim n l ` s21dn 3n 4n 2 1

This limit does not exist, so the series diverges by the Test for Divergence. ■

EXAMPLE 3 Test the series o `

n−1 s21dn11 n2 n3 1 1 for convergence or divergence.

SOLUTION The given series is alternating so we try to verify conditions (i) and (ii) of the Alternating Series Test. Condition (i): Unlike the situation in Example 1, it is not obvious that the sequence given by bn −n2ysn3 1 1d is decreasing. However, if we consider the related function fsxd −x 2ysx 3 1 1d, we find that f9sxd −xs2 2 x 3d sx 3 1 1d2 Since we are considering only positive x, we see that f9sxd , 0 if 2 2 x 3 , 0, that is, x . s 3 2 . Thus f is decreasing on the interval (s 3 2 , `). This means that fsn 1 1d , fsnd and therefore bn11 , bn when n > 2. (The inequality b2 , b1 can be verified directly but all that really matters is that the sequence hbnj is eventually decreasing.) Condition (ii) is readily verified:

n l ` bn −lim | lim | n l ` n2 n3 1 1 −lim n l ` 1yn 1 1 1yn 3 −0

Thus the given series is convergent by the Alternating Series Test. ■

■ Estimating Sums of Alternating Series A partial sum sn of any convergent series can be used as an approximation to the total sum s, but this is not of much use unless we can estimate the accuracy of the approximation. The error involved in using s < sn is the remainder Rn −s 2 sn. The next theorem says that for series that satisfy the conditions of the Alternating Series Test, the size of the error is smaller than bn11, which is the absolute value of the first neglected term.

Alternating Series Estimation Theorem If s − s21dn21bn , where bn . 0, is the sum of an alter­nating series that satisfies

(i) bn11 < bn and (ii) lim n l ` bn −0

then |Rn| −|s 2 sn| < bn11 You can see geometrically why the Alternating Series Estimation Theorem is true by looking at Figure 1. Notice that s 2 s4 , b5, | s 2 s5| , b6, and so on. Notice also that s lies between any two consecutive partial sums.

PROOF We know from the proof of the Alternating Series Test that s lies between any two consecutive partial sums sn and sn11. (There we showed that s is larger than all the even partial sums. A similar argument shows that s is smaller than all the odd sums.) It follows that |s 2 sn| < |sn11 2 sn| −bn11 ■ Instead of verifying condition (i) of the Alternating Series Test by com­ puting a derivative, we could verify that bn11 , bn directly by using the tech­ni­que of Solution 1 in Example 11.1.13.

EXAMPLE 4 Find the sum of the series o `

n−0 s21dn n! correct to three decimal places.

SOLUTION We first observe that the series is convergent by the Alternating Series Test because

(i) bn11 − 1 sn 1 1d! − 1 n! sn 1 1d , 1 n! −bn (ii) 0 , 1 | n! , 1 | n l 0 so bn −1 n! l 0 as n l `

To get a feel for how many terms we need to use in our approximation, let’s write out the first few terms of the series:

s −1 | 0! 2 1 | 1! 1 1 | 2! 2 1 | 3! 1 1 | 4! 2 1 | 5! 1 1 | 6! 2 1 7! 1 ∙ ∙ ∙ −1 2 1 1 1 | 2 2 1 | 6 1 1 24 2 1 120 1 1 720 2 1 5040 1 ∙∙∙

Notice that | b7 − | 5040 , | 1 | 5000 −0.0002 | 1

and | s6 −1 2 1 1 1 | 2 2 1 | 6 1 1 | 24 2 | 120 1 | 1 | 720 < 0.368056 | 1

By the Alternating Series Estimation Theorem we know that |s 2 s6| < b7 , 0.0002 This error of less than 0.0002 does not affect the third decimal place, so we have s < 0.368 correct to three decimal places. ■

NOTE The rule that the error (in using sn to approximate s) is smaller than the first neglected term is, in general, valid only for alternating series that satisfy the conditions of the Alternating Series Estimation Theorem. The rule does not apply to other types of series.

■ Absolute Convergence and Conditional Convergence Given any series an , we can consider the corresponding series

o `

n−1 |an| −|a1| 1 |a2| 1 |a3| 1 ∙ ∙ ∙

whose terms are the absolute values of the terms of the original series.

1 absolute values |an| is convergent. We have discussed convergence tests for series with positive terms and for alternating series. But what if the signs of the terms switch back and forth irregularly? We will see in Example 7 that the idea of absolute convergence sometimes helps in such cases. Notice that if an is a series with positive terms, then |an| −an and so absolute convergence is the same as convergence in this case.

EXAMPLE 5 The alternating series

o `

n−1 s21dn21 n2 −1 2 1 | 22 1 1 | 32 2 1 42 1 ∙ ∙ ∙ By definition, 0! −1.

In Section 11.10 we will prove that ex −o ` n−0 xnyn! for all x, so what we have obtained in Example 4 is actually an approximation to the number e21.

Definition A series an is called absolutely convergent if the series of

is absolutely convergent because

o `

n−1 Z s21dn21 n2 Z −o `

n−1 1 | n2 −1 1 1 | 22 1 1 | 32 1 1 42 1 ∙∙∙

is a convergent p-series ( p −2). ■

2

EXAMPLE 6 We know from Example 1 that the alternating harmonic series

o `

n−1 s21dn21 n −1 2 1 | 2 1 1 | 3 2 1 4 1 ∙∙∙

is convergent, but it is not absolutely convergent because the corresponding series of absolute values is

o `

n−1 Z s21dn21 n Z −o `

n−1 1 | n −1 1 1 | 2 1 1 | 3 1 1 4 1 ∙ ∙ ∙

which is the harmonic series ( p-series with p −1) and is therefore divergent. Thus the alternating harmonic series is conditionally convergent. ■

Example 6 shows that it is possible for a series to be convergent but not absolutely convergent. However, the following theorem states that absolute convergence implies convergence.

3 Theorem If a series an is absolutely convergent, then it is convergent. You can think of absolute convergence as a stronger type of convergence. An absolutely convergent series, like the one in Example 5, will converge regardless of the signs of its terms, whereas the series in Example 6 will not converge if we change all of its negative terms to positive. PROOF Observe that the inequality 0 < an 1 |an| < 2|an| is true because |an| is either an or 2an. If an is absolutely convergent, then |an| is convergent, so 2|an| is convergent. Therefore, by the Direct Comparison Test, (an 1 |an|) is convergent. Then o an −o (an 1 |an|) 2 o |an| is the difference of two convergent series and is therefore convergent. ■

EXAMPLE 7 Determine whether the series

o `

n−1 cos n n2 −cos 1 12 1 cos 2 22 1 cos 3 32 1 ∙∙∙

is convergent or divergent. Definition A series an is called conditionally convergent if it is convergent but not absolutely convergent; that is, if an converges but |an| diverges.

SOLUTION This series has both positive and negative terms, but it is not alternating. (The first term is positive, the next three are negative, and the following three are positive: the signs change irregularly.) We can apply the Direct Comparison Test to the series of absolute values

o `

n−1 Z cos n n2 Z −o `

n−1 |cos n| n2 Since |cos n| < 1 for all n, we have |cos n| n2 < 1 n2 We know that 1yn2 is convergent ( p-series with p −2) and therefore |cos n|yn2 is convergent by the Direct Comparison Test. Thus the given series scos ndyn2 is absolutely convergent and therefore convergent by Theorem 3. ■

EXAMPLE 8 Determine whether the series is absolutely convergent, conditionally convergent, or divergent.

(a) o `

n−1 s21dn n3 (b) o `

n−1 s21dn s 3 n (c) o `

n−1 s21dn n 2n 1 1 SOLUTION (a) Because the series

o `

n−1 ` s21dn n3 ` −o `

n−1 1 n3

converges ( p-series with p −3), the given series is absolutely convergent. (b) We first test for absolute convergence. The series

o `

n−1 ` s21dn s 3 n ` −o `

n−1 1 s 3 n diverges ( p-series with p −1 3), so the given series is not absolutely convergent. The given series converges by the Alternating Series Test (bn11 < bn and limn l ` bn −0). Since the series converges but is not absolutely convergent, it is conditionally convergent. (c) This series is alternating but

n l ` an −lim | lim | n l ` s21dn n 2n 1 1

does not exist (see Figure 4), so the series diverges by the Test for Divergence. ■

■ Rearrangements The question of whether a given convergent series is absolutely convergent or condi­ tionally convergent has a bearing on the question of whether infinite sums behave like finite sums. If we rearrange the order of the terms in a finite sum, then of course the value of the sum remains unchanged. But this is not always the case for an infinite series. By a rearrangement of an infinite series an we mean a series obtained by simply changing the 0 n 0.5

an sn

FIGURE 3 Figure 3 shows the graphs of the terms an and partial sums sn of the series in Example 7. Notice that the series is not alternating but has positive and negative terms.

FIGURE 4 The terms of {an} are alternately close to 0.5 and 20.5. 0 n 0.5

_0.5 an

order of the terms. For instance, a rearrangement of an could start as follows:

a1 1 a2 1 a5 1 a3 1 a4 1 a15 1 a6 1 a7 1 a20 1 ∙ ∙ ∙

It turns out that if an is an absolutely convergent series with sum s, then any rearrangement of an has the same sum s. However, any conditionally convergent series can be rearranged to give a different sum. To illustrate this fact let’s consider the alternating harmonic series from Example 1. In Exercise 50 you are asked to show that

4 | 1 2 1 | 2 1 1 | 3 2 1 | 4 1 1 | 5 2 1 | 6 1 1 | 7 2 1 | 8 1 ∙ ∙ ∙−ln 2

If we multiply this series by 1 2, we get 1 | 2 2 1 | 4 1 1 | 6 2 1 | 8 1 ∙ ∙ ∙−1 | 2 ln 2

Inserting zeros between the terms of this series, we have

5 | 0 1 1 | 2 1 0 2 1 | 4 1 0 1 1 | 6 1 0 2 1 | 8 1 ∙∙∙−1 | 2 ln 2

Now we add the series in Equations 4 and 5 using Theorem 11.2.8:

6 | 1 1 1 | 3 2 1 | 2 1 1 | 5 1 1 | 7 2 1 | 4 1 ∙∙∙−3 | 2 ln 2

Notice that the series in (6) contains the same terms as in (4) but rearranged so that one neg­ative term occurs after each pair of positive terms. The sums of these series, however, are different. In fact, Riemann proved that if an is a conditionally convergent series and r is any real number whatsoever, then there is a rearrangement of an that has a sum equal to r. A proof of this fact is outlined in Exercise 52. Adding these zeros does not affect the sum of the series; each term in the sequence of partial sums is repeated, but the limit is the same.

11.5 Exercises

1. (a) What is an alternating series? (b) Under what conditions does an alternating series converge? (c) If these conditions are satisfied, what can you say about the remainder after n terms? 2–20 Test the series for convergence or divergence. 2. 2 | 3 2 2 | 5 1 2 | 7 2 2 | 9 1 2 | 11 2 ∙∙∙ 3. 22 | 5 1 4 | 6 2 6 | 7 1 8 | 8 2 10 | 9 1 ∙∙∙

4. 1 ln 3 2 1 ln 4 1 1 ln 5 2 1 ln 6 1 1 ln 7 2 ∙∙∙

5. o `

n−1 s21dn21 3 1 5n 6. o `

n−0 s21dn11 sn 1 1 7. o `

n−1 s21dn 3n 2 1 2n 1 1 8. o `

n−1 s21d n n2 n2 1 n 1 1 9. o `

n−1 s21dn e2n 10. o `

n−1 s21dn sn 2n 1 3

11. o `

n−1 s21dn11 n2 n3 1 4 12. o `

n−1 s21dn n 2n

13. o `

n−1 s21dn21e 2yn 14. o `

n−1 s21dn21 arctan n

15. o `

n−0 sin(n 1 1 2) 1 1 sn 16. o `

n−1 n cos n 2n

17. o `

n−1 s21dn sin n 18. o `

n−1 s21dn cos n

19. o `

n−1 s21dn n2 5n 20. o `

n−1 s21dn(sn 1 1 2 sn )

41–44 Approximate the sum of the series correct to four decimal places.

41. o `

n−1 s21dn s2nd! 42. o `

n−1 s21dn11 n6

43. o `

n−1 s21dnne22n 44. o `

n−1 s21dn21 n4 n

45. Is the 50th partial sum s50 of the alternating series ` n−1 s21dn21yn an overestimate or an underestimate of the total sum? Explain.

46 – 48 For what values of p is each series convergent?

46. o `

n−1 s21dn21 n p

47. o `

n−1 s21dn n 1 p 48. o `

n−2 s21dn21 sln nd p n

49. Show that the series s21dn21bn , where bn −1yn if n is odd and bn −1yn2 if n is even, is divergent. Why does the Alternating Series Test not apply?

50. Use the following steps to show that

o `

n−1 s21dn21 n −ln 2

Let hn and sn be the partial sums of the harmonic and alter­ nating harmonic series. (a) Show that s2n −h2n 2 hn . (b) From Exercise 11.3.46 we have

hn 2 ln n l as n l `

and therefore

h2n 2 lns2nd l as n l `

Use these facts together with part (a) to show that s2n l ln 2 as n l `.

51. Given any series an, we define a series an1 whose terms are all the positive terms of an and a series an2 whose terms are all the negative terms of an . To be specific, we let an1 −an 1 | an| 2 an2 −an 2 | an| 2

Notice that if an . 0, then an1−an and an2 −0, whereas if an , 0, then an2−an and an1 −0. (a) If an is absolutely convergent, show that both of the series an1 and an2 are convergent. (b) If an is conditionally convergent, show that both of the series an1 and an2 are divergent. 21. (a) What does it mean for a series to be absolutely convergent? (b) What does it mean for a series to be conditionally convergent? (c) If the series of positive terms ` n−1 bn converges, then what can you say about the series ` n−1 s21dnbn? 22–34 Determine whether the series is absolutely convergent, conditionally convergent, or divergent.

22. o `

n−1 s21dn n4 23. o `

n−1 s21dn21 s 3 n 2

24. o `

n−0 s21dn11 n2 n2 1 1 25. o `

n−1 s21dn 5n 1 1

26. o `

n−1 2n n2 1 1 27. o `

n−1 s21dn n2 1 1

28. o `

n−1 sin n 2n 29. o `

n−1 1 1 2 sin n n3

30. o `

n−1 s21dn21 n n2 1 4 31. o `

n−2 s21dn ln n

32. o `

n−1 s21dn n sn3 1 2 33. o `

n−1 cos n 3n 1 2

34. o `

n−2 s21dn n ln n

35–36 Graph both the sequence of terms and the sequence of partial sums on the same screen. Use the graph to make a rough estimate of the sum of the series. Then use the Alternating Series Estimation Theorem to estimate the sum correct to four decimal places.

35. o `

n−1 s20.8dn n! 36. o `

n−1 s21dn21 n 8n

37–40 Show that the series is convergent. How many terms of the series do we need to add in order to find the sum to the indicated accuracy?

37. o `

n−1 s21dn11 n6 (| error| , 0.00005)

38. o `

n−1 (21 | 3) | n n (| error| , 0.0005)

39. o `

n−1 s21dn21 n2 2n (| error| , 0.0005)

40. o `

n−1 S21 nD n (| error| , 0.00005) ;
