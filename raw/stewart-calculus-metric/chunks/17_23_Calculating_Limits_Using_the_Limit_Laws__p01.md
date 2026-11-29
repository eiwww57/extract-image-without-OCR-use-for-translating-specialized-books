# 2.3 Calculating Limits Using the Limit Laws

# CHAPTER 2    Limits and Derivatives

41. Find the vertical asymptote of the function f sxd −x 2 1 2x 1 4 42. (a) Find the vertical asymptotes of the function y − x 2 1 1 3x 2 2x 2

(b) Confirm your answer to part (a) by graphing the function. 43. Determine lim x l x 3 2 1 and lim x l x 3 2 1

(a) by evaluating f sxd −1ysx 3 2 1d for values of x that approach 1 from the left and from the right,

(b) by reasoning as in Example 7, and

(c) from a graph of f. 44. (a) By graphing the function f sxd −cos 2x 2 cos x x 2

and zooming in toward the point where the graph crosses the y-axis, estimate the value of lim x l 0 f sxd.

(b) Check your answer in part (a) by evaluating f sxd for values of x that approach 0. 45. (a) Estimate the value of the limit lim x l 0 s1 1 xd1yx to five decimal places. Does this number look familiar?

(b) Illustrate part (a) by graphing the function y −s1 1 xd1yx. 46. (a) Graph the function f sxd −e x 1 ln| x 2 4| for 0 < x < 5. Do you think the graph is an accurate representation of f?

(b) How would you get a graph that represents f better? 47. (a) Evaluate the function f sxd −x 2 2 s2xy1000d for x −1, 0.8, 0.6, 0.4, 0.2, 0.1, and 0.05, and guess the value of x l0 Sx 2 2 2x 1000D

(b) Evaluate f sxd for x −0.04, 0.02, 0.01, 0.005, 0.003, and 0.001. Guess again. ; ; ; ; ; 48. (a) Evaluate the function hsxd −tan x 2 x x 3

for x −1, 0.5, 0.1, 0.05, 0.01, and 0.005.

(b) Guess the value of lim x l 0 tan x 2 x x 3 .

(c) Evaluate hsxd for successively smaller values of x until you finally reach a value of 0 for hsxd. Are you still confident that your guess in part (b) is correct? Explain why you eventually obtained 0 values. (In Section 4.4 a method for evaluating this limit will be explained.)

(d) Graph the function h in the viewing rectangle f21, 1g by f0, 1g. Then zoom in toward the point where the graph crosses the y-axis to estimate the limit of hsxd as x approaches 0. Continue to zoom in until you observe distortions in the graph of h. Compare with the results of part (c). 49. Use a graph to estimate the equations of all the vertical asymptotes of the curve y −tans2 sin xd 2 < x < Then find the exact equations of these asymptotes. 50. Consider the function f sxd −tan 1 x .

(a) Show that f sxd −0 for x −1 , 1 2 , 1 3 , . . .

(b) Show that f sxd −1 for x −4 , 4 5 , 4 9 , . . .

(c) What can you conclude about lim x l 01 tan 1 x ? 51. In the theory of relativity, the mass of a particle with velocity v is m − m0 s1 2 v2yc2 where m0 is the mass of the particle at rest and c is the speed of light. What happens as v l c2? ; ; Calculating Limits Using the Limit Laws ■ Properties of Limits In Section 2.2 we used calculators and graphs to guess the values of limits, but we saw that such methods don’t always lead to the correct answers. In this section we use the following properties of limits, called the Limit Laws, to calculate limits. 2.3

SECTION 2.3 Calculating Limits Using the Limit Laws Limit Laws Suppose that c is a constant and the limits x l a fsxd and lim x l a tsxd exist. Then 1. lim x l a f fsxd 1 tsxdg −lim x l a fsxd 1 lim x l a tsxd 2. lim x l a f fsxd 2 tsxdg −lim x l a fsxd 2 lim x l a tsxd 3. lim x l a fcfsxdg −c lim x l a fsxd 4. lim x l a f fsxd tsxdg −lim x l a fsxd ? lim x l a tsxd 5. lim x l a fsxd tsxd − x l a fsxd x l a tsxd if lim x l a tsxd ± 0 These five laws can be stated verbally as follows: 1. The limit of a sum is the sum of the limits. 2. The limit of a difference is the difference of the limits. 3. The limit of a constant times a function is the constant times the limit of the function. 4. The limit of a product is the product of the limits. 5. The limit of a quotient is the quotient of the limits (provided that the limit of the denominator is not 0). It is easy to believe that these properties are true. For instance, if fsxd is close to L and tsxd is close to M, it is reasonable to conclude that fsxd 1 tsxd is close to L 1 M. This gives us an intuitive basis for believing that Law 1 is true. In Section 2.4 we give a precise definition of a limit and use it to prove this law. The proofs of the remaining laws are given in Appendix F. EXAMPLE 1 Use the Limit Laws and the graphs of f and t in Figure 1 to evaluate the following limits, if they exist. (a) lim x l 22 f fsxd 1 5tsxdg (b) lim x l 1 f fsxdtsxdg (c) lim x l 2 fsxd tsxd SOLUTION (a) From the graphs of f and t we see that x l 22 fsxd −1 and lim x l 22 tsxd −21 Therefore we have x l 22 f fsxd 1 5tsxdg −lim x l 22 fsxd 1 lim x l 22 f5tsxdg (by Limit Law 1) −lim x l 22 fsxd 1 5 lim x l 22 tsxd (by Limit Law 3) −1 1 5s21d −24 Sum Law Difference Law Constant Multiple Law Product Law Quotient Law y f g FIGURE 1

# CHAPTER 2    Limits and Derivatives

(b) We see that lim x l 1 fsxd −2. But lim x l 1 tsxd does not exist because the left and right limits are different: x l 12 tsxd −22 lim x l 11 tsxd −21 So we can’t use Law 4 for the desired limit. But we can use Law 4 for the one-sided limits: x l 12 f fsxd tsxdg −lim x l12 fsxd lim x l12 tsxd −2 s22d −24 x l 11 f fsxd tsxdg −lim x l11 fsxd lim x l11 tsxd −2 s21d −22 The left and right limits aren’t equal, so lim x l 1 f fsxd tsxdg does not exist. (c) The graphs show that x l 2 fsxd < 1.4 and lim x l 2 tsxd −0 Because the limit of the denominator is 0, we can’t use Law 5. The given limit does not exist because the denominator approaches 0 while the numerator approaches a nonzero number. ■ If we use the Product Law repeatedly with tsxd −fsxd, we obtain the following law. 6. lim x l a f fsxdgn −f lim x l a fsxdg n where n is a positive integer A similar property, which you are asked to prove in Exercise 2.5.69, holds for roots: 7. lim x l a s n fsxd −s n lim x l a fsxd where n is a positive integer fIf n is even, we assume that lim x l a fsxd . 0.g In applying these seven limit laws, we need to use two special limits: 8. lim x l a c −c 9. lim x l a x −a These limits are obvious from an intuitive point of view (state them in words or draw graphs of y −c and y −x), but proofs based on the precise definition are requested in Exercises 2.4.23–24. If we now put fsxd −x in Law 6 and use Law 9, we get a useful special limit for power functions. 10. lim x l a x n −a n where n is a positive integer Power Law Root Law

SECTION 2.3 Calculating Limits Using the Limit Laws If we put fsxd −x in Law 7 and use Law 9, we get a similar special limit for roots. (For square roots the proof is outlined in Exercise 2.4.37.) 11. lim x l a s n x −s n a where n is a positive integer (If n is even, we assume that a . 0.) EXAMPLE 2 Evaluate the following limits and justify each step. (a) lim x l 5 s2x 2 2 3x 1 4d (b) lim x l 22 x 3 1 2x 2 2 1 5 2 3x SOLUTION (a) lim x l 5 s2x 2 2 3x 1 4d −lim x l 5 s2x 2d 2 lim x l 5 s3xd 1 lim x l 5 4 (by Laws 2 and 1)

−2 lim x l 5 x 2 2 3 lim x l 5 x 1 lim x l 5 4

(by 3)

−2s52d 2 3s5d 1 4

(by 10, 9, and 8)

−39 (b) We start by using Law 5, but its use is fully justified only at the final stage when we see that the limits of the numerator and denominator exist and the limit of the denominator is not 0. x l 22 x 3 1 2x 2 2 1 5 2 3x − x l 22 sx 3 1 2x 2 2 1d x l 22 s5 2 3xd (by Law 5)

− x l x 3 1 2

x l 22 x 2 2 lim x l 22 1 x l 22 5 2 3 lim x l 22 x (by 1, 2, and 3) −s22d3 1 2s22d2 2 1 5 2 3s22d (by 10, 9, and 8) −2 1

■ ■ Evaluating Limits by Direct Substitution In Example 2(a) we determined that lim x l 5 fsxd −39, where fsxd −2x 2 2 3x 1 4. Notice that fs5d −39; in other words, we would have gotten the correct result simply by substituting 5 for x. Similarly, direct substitution provides the correct answer in part (b). The functions in Example 2 are a polynomial and a rational function, respectively, and similar use of the Limit Laws proves that direct substitution always works for such functions (see Exercises 59 and 60). We state this fact as follows. Direct Substitution Property If f is a polynomial or a rational function and a is in the domain of f, then x l a fsxd −fsad Newton and Limits Isaac Newton was born on Christmas Day in 1642, the year of Galileo’s death. When he entered Cambridge University in 1661 Newton didn’t know much mathematics, but he learned quickly by reading Euclid and Descartes and by attending the lectures of Isaac Barrow. Cam­bridge was closed because of the plague from 1665 to 1666, and Newton returned home to refle t on what he had learned. Those two years were amazingly productive for at that time he made four of his major discoveries: (1) his repre­senta­tion of functions as sums of infini e series, including the binomial theorem; (2) his work on differential and integral calculus; (3) his laws of motion and law of universal gravitation; and (4) his prism experiments on the nature of light and color. Because of a fear of controversy and criticism, he was reluctant to publish his discoveries and it wasn’t until 1687, at the urging of the astronomer Halley, that Newton published Principia Mathematica. In this work, the great­est scientific t eatise ever written, Newton set forth his version of calculus and used it to investigate mechanics, fluid dynamic , and wave motion, and to explain the motion of planets and comets. The beginnings of calculus are found in the calculations of areas and volumes by ancient Greek scholars such as Eudoxus and Archimedes. Although aspects of the idea of a limit are implicit in their “method of exhaustion,” Eudoxus and Archimedes never explicitly formulated the concept of a limit. Like­wise, mathematicians such as Cavalieri, Fermat, and Barrow, the immediate precursors of Newton in the development of calculus, did not actually use limits. It was Isaac Newton who was the first o talk explicitly about limits. He explained that the main idea behind limits is that quantities “approach nearer than by any given difference.” Newton stated that the limit was the basic concept in calculus, but it was left to later mathe­maticians like Cauchy to clarify his ideas about limits.

# CHAPTER 2    Limits and Derivatives

Functions that have the Direct Substitution Property are called continuous at a and will be studied in Section 2.5. However, not all limits can be evaluated initially by direct substitution, as the following examples show. EXAMPLE 3 Find lim x l 1 x 2 2 1 x 2 1 . SOLUTION Let fsxd −sx 2 2 1dysx 2 1d. We can’t find the limit by substituting x −1 because fs1d isn’t defined. Nor can we apply the Quotient Law, because the limit of the denominator is 0. Instead, we need to do some preliminary algebra. We factor the numerator as a difference of squares: x 2 2 1 x 2 1 −sx 2 1dsx 1 1d x 2 1 The numerator and denominator have a common factor of x 2 1. When we take the limit as x approaches 1, we have x ± 1 and so x 2 1 ± 0. Therefore we can cancel the common factor, x 2 1, and then compute the limit by direct substitution as follows: x l 1 x 2 2 1 x 2 1 −lim x l 1 sx 2 1dsx 1 1d x 2 1 −lim x l 1 sx 1 1d −1 1 1 −2 The limit in this example arose in Example 2.1.1 in finding the tangent to the parabola y −x 2 at the point s1, 1d. ■ NOTE In Example 3 we were able to compute the limit by replacing the given function fsxd −sx 2 2 1dysx 2 1d by a simpler function, tsxd −x 1 1, that has the same limit. This is valid because fsxd −tsxd except when x −1, and in computing a limit as x approaches 1 we don’t consider what happens when x is actually equal to 1. In general, we have the following useful fact. If fsxd −tsxd when x ± a, then lim xla fsxd −lim x la tsxd, provided the limits exist. EXAMPLE 4 Find lim x l1 tsxd where tsxd −H x 1 1

if x ± 1 if x −1 SOLUTION Here t is defined at x −1 and ts1d −, but the value of a limit as x approaches 1 does not depend on the value of the function at 1. Since tsxd −x 1 1 for x ± 1, we have

x l 1 tsxd −lim x l 1 sx 1 1d −2 ■ Note that the values of the functions in Examples 3 and 4 are identical except when x −1 (see Figure 2) and so they have the same limit as x approaches 1. Notice that in Example 3 we do not have an infinite limit even though the denominator approaches 0 as x l 1. When both numerator and denominator approach 0, the limit may be infinite or it may be some finite value. y=© y y=ƒ y FIGURE 2 The graphs of the functions f (from Example 3) and t (from Example 4)

SECTION 2.3 Calculating Limits Using the Limit Laws EXAMPLE 5 Evaluate lim h l 0 s3 1 hd2 2 9 h . SOLUTION If we define Fshd −s3 1 hd2 2 9 h then, as in Example 3, we can’t compute lim h l 0 Fshd by letting h −0 because Fs0d is undefined. But if we simplify Fshd algebraically, we find that Fshd −s9 1 6h 1 h 2d 2 9 h −6h 1 h 2 h −hs6 1 hd h −6 1 h (Recall that we consider only h ± 0 when letting h approach 0.) Thus

h l 0 s3 1 hd2 2 9 h −lim h l 0 s6 1 hd −6 ■ EXAMPLE 6 Find lim t l 0 st 2 1 9 2 3 t 2 . SOLUTION We can’t apply the Quotient Law immediately because the limit of the denominator is 0. Here the preliminary algebra consists of rationalizing the numerator: t l 0 st 2 1 9 2 3 t 2 −lim t l 0 st 2 1 9 2 3 t 2 st 2 1 9 1 3 st 2 1 9 1 3 −lim t l 0 st 2 1 9d 2 9 t 2(st 2 1 9 1 3) −lim t l 0 t 2 t 2(st 2 1 9 1 3) −lim t l 0 st 2 1 9 1 3 − slim t l0 st 2 1 9d 1 3 (Here we use several properties of limits: 5, 1, 7, 8, 10.) − 3 1 3 −1 This calculation confirms the guess that we made in Example 2.2.1. ■

# CHAPTER 2    Limits and Derivatives

■ Using One-Sided Limits Some limits are best calculated by first finding the left- and right-hand limits. The following theorem is a reminder of what we discovered in Section 2.2. It says that a twosided limit exists if and only if both of the one-sided limits exist and are equal. 1 Theorem lim x l a fsxd −L if and only if lim x l a2 fsxd −L −lim x l a1 fsxd When computing one-sided limits, we use the fact that the Limit Laws also hold for one-sided limits. EXAMPLE 7 Show that lim x l 0 |x| −0. SOLUTION Recall that |x| −H 2x if x > 0 if x , 0 Since |x| −x for x . 0, we have x l x l 01 x −0 For x , 0 we have |x| −2x and so x l x l 02 s2xd −0 Therefore, by Theorem 1,

x l 0 |x| −0 ■ EXAMPLE 8 Prove that lim x l 0 |x| x does not exist. SOLUTION Using the facts that |x| −x when x . 0 and |x| −2x when x , 0, we have x l −lim x l 01 x x −lim x l 01 1 −1 x l −lim x l 02 2x −lim x l 02 s21d −21 Since the right- and left-hand limits are different, it follows from Theorem 1 that lim x l 0 |x| yx does not exist. The graph of the function fsxd −|x| yx is shown in Figure 4 and supports the one-sided limits that we found. ■ EXAMPLE 9 If fsxd −H sx 2 4 8 2 2x if x . 4 if x , 4 determine whether lim x l 4 fsxd exists. The result of Example 7 looks plausible from Figure 3. y y=|x| FIGURE 3 _1 y y= |x| FIGURE 4

SECTION 2.3 Calculating Limits Using the Limit Laws SOLUTION Since fsxd −sx 2 4 for x . 4, we have x l 41 fsxd −lim x l 41 sx 2 4 −s4 2 4 −0 Since fsxd −8 2 2x for x , 4, we have x l 42 fsxd −lim x l 42 s8 2 2xd −8 2 2 ? 4 −0 The right- and left-hand limits are equal. Thus the limit exists and x l 4 fsxd −0 The graph of f is shown in Figure 5. ■ EXAMPLE 10 The greatest integer function is defined by v xb −the largest integer that is less than or equal to x. (For instance, v4b −4, v4.8b −4, v b −3, vs2 b −1, v21 2 b −21.) Show that lim x l3 v xb does not exist. SOLUTION The graph of the greatest integer function is shown in Figure 6. Since v xb −3 for 3 < x , 4, we have x l 31 v xb −lim x l 31 3 −3 Since v xb −2 for 2 < x , 3, we have x l 32 v xb −lim x l 32 2 −2 Because these one-sided limits are not equal, lim xl3 vxb does not exist by Theorem 1. ■ ■ The Squeeze Theorem The following two theorems describe how the limits of functions are related when the values of one function are greater than (or equal to) those of another. Their proofs can be found in Appendix F. 2 Theorem If fsxd < tsxd when x is near a (except possibly at a) and the limits of f and t both exist as x approaches a, then x l a fsxd < lim x l a tsxd 3 The Squeeze Theorem If fsxd < tsxd < hsxd when x is near a (except possibly at a) and x l a fsxd −lim x l a hsxd −L then x l a tsxd −L The Squeeze Theorem, which is sometimes called the Sandwich Theorem or the Pinching Theorem, is illustrated by Figure 7. It says that if tsxd is squeezed between fsxd and hsxd near a, and if f and h have the same limit L at a, then t is forced to have the same limit L at a. It is shown in Example 2.4.4 that lim x l 01 sx −0. y FIGURE 5 Other notations for v x b are fxg and :x;. The greatest integer function is sometimes called the floor function. y=[x] y FIGURE 6 Greatest integer function y a f g h FIGURE 7

# CHAPTER 2    Limits and Derivatives

EXAMPLE 11 Show that lim x l 0 x 2 sin 1 x −0. SOLUTION First note that we cannot rewrite the limit as the product of the limits lim x l 0 x 2 and lim x l 0 sins1yxd because lim x l 0 sins1yxd does not exist (see Example 2.2.5). We can find the limit by using the Squeeze Theorem. To apply the Squeeze Theorem we need to find a function f smaller than tsxd −x 2 sins1yxd and a function h bigger than t such that both fsxd and hsxd approach 0 as x l 0. To do this we use our knowledge of the sine function. Because the sine of any number lies between 21 and 1, we can write 21 < sin 1 x < 1 Any inequality remains true when multiplied by a positive number. We know that x 2 > 0 for all x and so, multiplying each side of the inequalities in (4) by x 2, we get 2x 2 < x 2 sin 1 x < x 2 as illustrated by Figure 8. We know that x l 0 x 2 −0 and lim x l 0 s2x 2d −0 Taking fsxd −2x 2, tsxd −x 2 sins1yxd, and hsxd −x 2 in the Squeeze Theorem, we obtain

x l 0 x 2 sin 1 x −0 ■ y=≈ y=_≈ y FIGURE 8 y −x 2 sins1yxd 2.3 Exercises 1. Given that x l 2 f sxd −4 x l 2 tsxd −22 x l 2 hsxd −0 find the limits that exist. If the limit does not exist, explain why.

(a) lim x l 2 f f sxd 1 5tsxdg (b) lim x l 2 ftsxdg3

(c) lim x l 2 sf sxd (d) lim x l 2 3f sxd tsxd

(e) lim x l 2 tsxd hsxd (f ) lim x l 2 tsxdhsxd f sxd 2. The graphs of f and t are given. Use them to evaluate each limit, if it exists. If the limit does not exist, explain why.

(a) lim x l 2 f f sxd 1 tsxdg (b) lim x l 0 f f sxd 2 tsxdg

(c) lim x l 21 f f sxdtsxdg (d) lim x l 3 f sxd tsxd

(e) lim x l 2 fx 2f sxdg (f ) f s21d 1 lim x l 21 tsxd y=© y=ƒ y y 3–9 Evaluate the limit and justify each step by indicating the appropriate Limit Law(s). 3. lim x l 5 s4x 2 2 5xd 4. lim xl 23 s2x 3 1 6x 2 2 9d 5. lim v l 2 sv 2 1 2vds2v 3 2 5d 6. lim t l 7 3t 2 1 1 t 2 2 5t 1 2 7. lim u l 22 s9 2 u 3 1 2u 2 8. lim x l 3 s 3 x 1 5 s2x 2 2 3xd 9. lim t l 21 S 2t 5 2 t 4 5t 2 1 4D

SECTION 2.3 Calculating Limits Using the Limit Laws 36. (a) Use a graph of f sxd −s3 1 x 2 s3

to estimate the value of limx l 0 f sxd to two decimal places.

(b) Use a table of values of f sxd to estimate the limit to four decimal places.

(c) Use the Limit Laws to find the exact value of the limit. 37. Use the Squeeze Theorem to show that x l 0 x 2 cos 20x −0 Illustrate by graphing the functions f sxd −2x 2, tsxd −x 2 cos 20x, and hsxd −x 2 on the same screen. 38. Use the Squeeze Theorem to show that x l 0 sx 3 1 x 2 sin x −0 Illustrate by graphing the functions f, t, and h (in the notation of the Squeeze Theorem) on the same screen. 39. If 4x 2 9 < f sxd < x 2 2 4x 1 7 for x > 0, find lim x l 4 f sxd. 40. If 2x < tsxd < x 4 2 x 2 1 2 for all x, evaluate lim x l 1 tsxd. 41. Prove that lim x l 0 x 4 cos 2 x −0. 42. Prove that lim x l 01 sx esinsyxd −0. 43–48 Find the limit, if it exists. If the limit does not exist, explain why. 43. lim x l 24 (|x 1 4| 2 2x) 44. x l 2x 1 8 45. x l 0.52 2x 2 1 | 2x 3 2 x 2|

46. x l 22 2 2 | x| 2 1 x 47. lim x l 02 S x 2 48. lim x l 01 S x 2 49. The Signum Function The signum (or sign) function, denoted by sgn, is defined by sgn x −H if x , 0 if x −0 if x . 0

(a) Sketch the graph of this function.

(b) Find each of the following limits or explain why it does not exist. (i) x l 01 sgn x (ii) x l 02 sgn x (iii) lim x l 0 sgn x (iv) lim x l 0 | sgn x| ; ; ; 10. (a) What is wrong with the following equation? x 2 1 x 2 6 x 2 2 −x 1 3

(b) In view of part (a), explain why the equation x l 2 x 2 1 x 2 6 x 2 2 −lim x l 2 sx 1 3d

is correct. 11–34 Evaluate the limit, if it exists. 11. lim xl 22 s3x 2 7d 12. lim xl 6 (8 2 1 2 x) 13. lim t l 4 t 2 2 2t 2 8 t 2 4

14. lim x l x 2 1 3x x 2 2 x 2 12 15. lim x l 2 x 2 1 5x 1 4 x 2 2

16. lim x l x 2 1 3x x 2 2 x 2 12 17. lim x l 22 x 2 2 x 2 6 3x 2 1 5x 2 2 18. lim x l 25 2x 2 1 9x 2 5 x 2 2 25 19. lim t l 3 t 3 2 27 t 2 2 9 20. u l 21 u 1 1 u 3 1 1 21. lim hl 0 sh 2 3d2 2 9 h

22. lim x l 9 9 2 x 3 2 sx 23. lim h l 0 s9 1 h 2 3 h

24. lim x l 2 2 x sx 1 2 2 2 25. lim x l x 2 1 x 2 3 26. lim h l 0 s22 1 hd21 1 221 h 27. lim t l 0 s1 1 t 2 s1 2 t t

28. lim t l 0 S t 2 t 2 1 tD 29. lim x l 16 4 2 sx 16x 2 x 2 30. lim x l 2 x 2 2 4x 1 4 x 4 2 3x 2 2 4 31. lim t l 0 S ts1 1 t 2 1 tD 32. lim x l24 sx 2 1 9 2 5 x 1 4 33. lim h l 0 sx 1 hd3 2 x 3 h

34. lim h l 0 sx 1 hd2 2 1 x 2 h 35. (a) Estimate the value of x l s1 1 3x 2 1

by graphing the function f sxd −xyss1 1 3x 2 1d.

(b) Make a table of values of f sxd for x close to 0 and guess the value of the limit.

(c) Use the Limit Laws to prove that your guess is correct. ;

# CHAPTER 2    Limits and Derivatives

50. Let tsxd −sgnssin xd.

(a) Find each of the following limits or explain why it does not exist. (i) x l 01 tsxd (ii) x l 02 tsxd (iii) lim x l 0 tsxd (iv) x l 1 tsxd (v) x l 2 tsxd (vi) lim x l tsxd

(b) For which values of a does lim x l a tsxd not exist?

(c) Sketch a graph of t. 51. Let tsxd −x 2 1 x 2 6 | x 2 2| .

(a) Find (i) lim x l 21 tsxd (ii) lim x l 22 tsxd

(b) Does limx l 2 tsxd exist?

(c) Sketch the graph of t. 52. Let f sxd −H x 2 1 1 sx 2 2d2 if x , 1 if x > 1

(a) Find lim x l12 f sxd and lim x l11 f sxd.

(b) Does lim x l1 f sxd exist?

(c) Sketch the graph of f. 53. Let Bstd −H 4 2 1 2 t st 1 c if t , 2 if t > 2 Find the value of c so that lim t l2 Bstd exists. 54. Let tsxd − 2 2 x 2 x 2 3 if x , 1 if x −1 if 1 , x < 2 if x . 2

(a) Evaluate each of the following, if it exists. (i) x l 12 tsxd (ii) lim x l 1 tsxd (iii) ts1d (iv) x l 22 tsxd (v) x l 21 tsxd (vi) lim x l 2 tsxd

(b) Sketch the graph of t. 55. (a) If the symbol v b denotes the greatest integer function defined in Example 10, evaluate (i) x l 221 v x b (ii) x l 22 v x b (iii) x l 22.4 v x b

(b) If n is an integer, evaluate (i) x l n2 v x b (ii) x l n1 v x b

(c) For what values of a does lim x l a v x b exist? 56. Let f sxd −vcos x b, 2 < x < .

(a) Sketch the graph of f.

(b) Evaluate each limit, if it exists. (i) lim x l 0 f sxd (ii) x l sy2d2 f sxd (iii) x l sy2d1 f sxd (iv) x l y2 f sxd

(c) For what values of a does lim x l a f sxd exist? 57. If f sxd −v x b 1 v2x b, show that lim x l 2 f sxd exists but is not equal to f s2d. 58. In the theory of relativity, the Lorentz contraction formula L −L0s1 2 v 2yc 2 expresses the length L of an object as a function of its velocity v with respect to an observer, where L0 is the length of the object at rest and c is the speed of light. Find limv l c2 L and interpret the result. Why is a left-hand limit necessary? 59. If p is a polynomial, show that lim xl a psxd −psad. 60. If r is a rational function, use Exercise 59 to show that lim x l a rsxd −rsad for every number a in the domain of r. 61. If lim x l 1 f sxd 2 8 x 2 1 −10, find lim x l 1 f sxd. 62. If lim x l 0 f sxd x 2 −5, find the following limits.

(a) lim x l 0 f sxd (b) lim x l 0 f sxd 63. If f sxd −H x 2 if x is rational if x is irrational prove that lim x l 0 f sxd −0. 64. Show by means of an example that lim x l a f f sxd 1 tsxdg may exist even though neither lim x l a f sxd nor lim x l a tsxd exists. 65. Show by means of an example that lim x l a f f sxd tsxdg may exist even though neither lim x l a f sxd nor lim x l a tsxd exists. 66. Evaluate lim x l 2 s6 2 x 2 2 s3 2 x 2 1 . 67. Is there a number a such that x l 22 3x 2 1 ax 1 a 1 3 x 2 1 x 2 2 exists? If so, find the value of a and the value of the limit. 68. The figure shows a fixed circle C1 with equation sx 2 1d2 1 y 2 −1 and a shrinking circle C2 with radius r and center the origin. P is the point s0, rd, Q is the upper point of intersection of the two circles, and R is the point of intersection of the line PQ and the x-axis. What happens to R as C2 shrinks, that is, as r l 01? y P Q C™ C¡ R
