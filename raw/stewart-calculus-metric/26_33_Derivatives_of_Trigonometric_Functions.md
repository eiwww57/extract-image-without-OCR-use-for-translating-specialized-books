# 3.3 Derivatives of Trigonometric Functions

SECTION 3.3 Derivatives of Trigonometric Functions 63. Extended Product Rule The Product Rule can be extended to the product of three functions.

(a) Use the Product Rule twice to prove that if f, t, and h are differentiable, then s fthd9 −f9th 1 ft9h 1 fth9.

(b) Taking f −t −h in part (a), show that dx f fsxdg3 −3f fsxdg2 f9sxd

(c) Use part (b) to differentiate y −e 3x. 64. (a) If Fsxd −f sxd tsxd, where f and t have derivatives of all orders, show that F99 −f99t 1 2f 9t9 1 ft99.

(b) Find similar formulas for F999 and F s4d.

(c) Guess a formula for F snd. 65. Find expressions for the first five derivatives of f sxd −x 2e x. Do you see a pattern in these expressions? Guess a formula for f sndsxd and prove it using mathematical induction. 66. Reciprocal Rule If t is differentiable, the Reciprocal Rule says that dx F tsxdG −2 t9sxd ftsxdg2

(a) Use the Quotient Rule to prove the Reciprocal Rule.

(b) Use the Reciprocal Rule to differentiate the function in Exercise 14.

(c) Use the Reciprocal Rule to verify that the Power Rule is valid for negative integers, that is, dx sx2nd −2nx2n21

for all positive integers n. was increasing at about $2250 per year (a little above the national average of about $1810 yearly). Use the Product Rule and these figures to estimate the rate at which total personal income was rising in Boulder in 2015. Explain the meaning of each term in the Product Rule. 60. A manufacturer produces bolts of a fabric with a fixed width. The quantity q of this fabric (measured in meters) that is sold is a function of the selling price p (in dollars per meter), so we can write q −f spd. Then the total revenue earned with selling price p is Rspd −pf spd.

(a) What does it mean to say that f s20d −10,000 and f 9s20d −2350?

(b) Assuming the values in part (a), find R9s20d and interpret your answer. 61. The Michaelis-Menten equation for the enzyme chymotrypsin is v − 0.14fSg 0.015 1 fSg

where v is the rate of an enzymatic reaction and [S] is the concentration of a substrate S. Calculate dvydfSg and interpret it. 62. The biomass Bstd of a fish population is the total mass of the members of the population at time t. It is the product of the number of individuals Nstd in the population and the average mass Mstd of a fish at time t. In the case of guppies, breeding occurs continually. Suppose that at time t −4 weeks the population is 820 guppies and is growing at a rate of 50 guppies per week, while the average mass is 1.2 g and is increasing at a rate of 0.14 gyweek. At what rate is the biomass increasing when t −4? Derivatives of Trigonometric Functions Before starting this section, you might need to review the trigonometric functions. In particular, it is important to remember that when we talk about the function f defined for all real numbers x by fsxd −sin x it is understood that sin x means the sine of the angle whose radian measure is x. A similar convention holds for the other trigonometric functions cos, tan, csc, sec, and cot. Recall from Section 2.5 that all of the trigonometric functions are continuous at every number in their domains. ■ Derivatives of the Trigonometric Functions If we sketch the graph of the function fsxd −sin x and use the interpretation of f9sxd as the slope of the tangent to the sine curve in order to sketch the graph of f9 (see 3.3 A review of the trigonometric func­ tions is given in Appendix D.

# CHAPTER 3    Differentiation Rules

Exercise 2.8.16), then it looks as if the graph of f9 may be the same as the cosine curve (see Figure 1). FIGURE 1 2π π π π π ƒ= y= sin x y y fª(x y= ) Let’s try to confirm our guess that if fsxd −sin x, then f9sxd −cos x. From the definition of a derivative, we have

f9sxd −lim h l 0 fsx 1 hd 2 fsxd h

−lim h l 0 sinsx 1 hd 2 sin x h

−lim h l 0 sin x cos h 1 cos x sin h 2 sin x h (using the addition formula for sine; see Appendix D)

−lim h l 0 F sin x cos h 2 sin x h 1 cos x sin h h G

−lim h l 0 Fsin x S cos h 2 1 h D 1 cos x S sin h h DG −lim h l 0 sin x lim h l 0 cos h 2 1 h 1 lim h l 0 cos x lim h l 0 sin h h Two of these four limits are easy to evaluate. Because we regard x as a constant when com­puting a limit as h l 0, we have h l 0 sin x −sin x and lim h l 0 cos x −cos x Later in this section we will prove that h l 0 sin h h −1 and h l 0 cos h 2 1 h −0

SECTION 3.3 Derivatives of Trigonometric Functions Putting these limits into (1), we get f9sxd −lim h l 0 sin x lim h l 0 cos h 2 1 h 1 lim h l 0 cos x lim h l 0 sin h h −ssin xd 0 1 scos xd 1 −cos x So we have proved the formula for the derivative of the sine function: dx ssin xd −cos x EXAMPLE 1 Differentiate y −x 2 sin x. SOLUTION Using the Product Rule and Formula 2, we have dy dx −x 2 d dx ssin xd 1 sin x d dx sx 2d

−x 2 cos x 1 2x sin x  ■ Using the same methods as in the proof of Formula 2, we can prove (see Exercise 26) that dx scos xd −2sin x The tangent function can also be differentiated by using the definition of a derivative, but it is easier to use the Quotient Rule together with Formulas 2 and 3: dx stan xd −d dx S sin x cos xD − cos x d dx ssin xd 2 sin x d dx scos xd cos2x −cos x cos x 2 sin x s2sin xd cos2x −cos2x 1 sin2x cos2x − cos2x −sec2x scos2x 1 sin2x −1d dx stan xd −sec2x The derivatives of the remaining trigonometric functions, csc, sec, and cot, can also be found easily using the Quotient Rule (see Exercises 23 –25). We collect all the _5 _4 y yª FIGURE 2 Figure 2 shows the graphs of the function of Example 1 and its deriva­ tive. Notice that y9 −0 whenever y has a horizontal tangent.

# CHAPTER 3    Differentiation Rules

differentiation formulas for trigonometric functions in the following table. Remember that they are valid only when x is measured in radians. Derivatives of Trigonometric Functions

dx ssin xd −cos x dx scsc xd −2csc x cot x

dx scos xd −2sin x dx ssec xd −sec x tan x

dx stan xd −sec2x dx scot xd −2csc2x When you memorize this table, it is helpful to notice that the minus signs go with the derivatives of the “cofunctions,” that is, cosine, cosecant, and cotangent. EXAMPLE 2 Differentiate fsxd − sec x 1 1 tan x . For what values of x does the graph of f have a horizontal tangent? SOLUTION The Quotient Rule gives f9sxd − s1 1 tan xd d dx ssec xd 2 sec x d dx s1 1 tan xd s1 1 tan xd2 −s1 1 tan xd sec x tan x 2 sec x sec2x s1 1 tan xd2 −sec x stan x 1 tan2x 2 sec2xd s1 1 tan xd2 −sec x stan x 2 1d s1 1 tan xd2 ssec2x −tan2x 1 1d Because sec x is never 0, we see that f9sxd −0 when tan x −1, and this occurs when x −y4 1 n , where n is an integer (see Figure 3). ■ Trigonometric functions are often used in modeling real-world phenomena. In particular, vibrations, waves, elastic motions, and other quantities that vary in a periodic manner can be described using trigonometric functions. In the following example we discuss an instance of simple harmonic motion. EXAMPLE 3 An object fastened to the end of a vertical spring is stretched 4 cm beyond its rest position and released at time t −0. (See Figure 4 and note that the downward direction is positive.) Its position at time t is s −fstd −4 cos t Find the velocity and acceleration at time t and use them to analyze the motion of the object. SOLUTION The velocity and acceleration are v −ds dt −d dt s4 cos td −4 d dt scos td −24 sin t a −dv dt −d dt s24 sin td −24 d dt ssin td −24 cos t _3 _π 2π π FIGURE 3 The horizontal tangents in Example 2 s _4 FIGURE 4

SECTION 3.3 Derivatives of Trigonometric Functions The object oscillates from the lowest point ss −4 cmd to the highest point ss −24 cmd. The period of the oscillation is 2, the period of cos t. The speed is | v| −4|sin t|, which is greatest when |sin t| −1, that is, when cos t −0. So the object moves fastest as it passes through its equilibrium position ss −0d. Its speed is 0 when sin t −0, that is, at the highest and lowest points. The acceleration a −24 cos t −0 when s −0. It has greatest magnitude at the highest and lowest points. See the graphs in Figure 5. ■ EXAMPLE 4 Find the 27th derivative of cos x. SOLUTION The first few derivatives of fsxd −cos x are as follows: f9sxd −2sin x f 0sxd −2cos x f -sxd −sin x f s4dsxd −cos x f s5dsxd −2sin x We see that the successive derivatives occur in a cycle of length 4 and, in particular, f sndsxd −cos x whenever n is a multiple of 4. Therefore f s24dsxd −cos x and, differentiating three more times, we have

f s27dsxd −sin x ■ ■ Two Special Trigonometric Limits In proving the formula for the derivative of sine we used two special limits, which we now prove.

l 0 sin

−1 PROOF Assume first that lies between 0 and y2. Figure 6(a) shows a sector of a circle with center O, central angle , and radius 1. BC is drawn perpendicular to OA. By the definition of radian measure, we have arc AB − . Also |BC| −|OB|sin −sin . From the diagram we see that |BC| , |AB| , arc AB Therefore sin , so sin

, 1 Let the tangent lines at A and B intersect at E. You can see from Figure 6(b) that the cir­cumference of a circle is smaller than the length of a circumscribed polygon, and so arc AB , |AE| 1 |EB|. Thus

−arc AB , |AE| 1 |EB| , |AE| 1 |ED| −|AD| −|OA| tan

−tan

√ s a π 2π t _4 FIGURE 5 PS Look for a pattern. (b) (a) B A E O ¨ B A O E FIGURE 6

# CHAPTER 3    Differentiation Rules

(In Appendix F the inequality < tan is proved directly from the definition of the length of an arc without resorting to geometric intuition as we did here.) Therefore we have

, sin

cos

so cos , sin

, 1 We know that lim l 0 1 −1 and lim l 0 cos −1, so by the Squeeze Theorem, we have

01 sin

−1 s0 , , y2d But the function ssin dy is an even function, so its right and left limits must be equal. Hence, we have

l 0 sin

−1 so we have proved Equation 5. ■ The first special limit we considered concerned the sine function. The following special limit involves cosine.

l 0 cos 2 1

−0 PROOF We multiply numerator and denominator by cos 1 1 in order to put the function in a form in which we can use limits that we know.

l 0 cos 2 1

−lim

l 0 S cos 2 1

cos 1 1 cos 1 1D −lim

l 0 cos2 2 1

scos 1 1d −lim

l 0 2sin2

scos 1 1d −2lim

l 0 S sin

sin

cos 1 1D −2lim

l 0 sin

l 0 sin

cos 1 1 −21 S 1 1 1D −0 (by Equation 5) ■ EXAMPLE 5 Find lim x l 0 sin 7x 4x . SOLUTION In order to apply Equation 5, we first rewrite the function by multiplying and dividing by 7: sin 7x 4x −7 4S sin 7x 7x D Note that sin 7x ± 7 sin x.

SECTION 3.3 Derivatives of Trigonometric Functions If we let −7x, then l 0 as x l 0, so by Equation 5 we have x l 0 sin 7x 4x −7 4 lim x l 0S sin 7x 7x D

−7 4 lim

l 0 sin

−7 4 1 −7 4 ■ EXAMPLE 6 Calculate lim x l 0 x cot x. SOLUTION Here we divide numerator and denominator by x: x l 0 x cot x −lim x l 0 x cos x sin x −lim x l 0 cos x sin x − x l 0 cos x x l 0 sin x −cos 0 (by the continuity of cosine and Equation 5) −1  ■ EXAMPLE 7 Find lim

l 0 cos 2 1 sin

. SOLUTION In order to use Equations 5 and 6 we divide numerator and denominator by :

l 0 cos 2 1 sin

−lim

l 0 cos 2 1

sin

−

l 0 cos 2 1

l 0 sin

−0 1 −0 ■ 3.3 Exercises 1–22 Differentiate. 1. f sxd −3 sin x 2 2 cos x 2. f sxd −tan x 2 4 sin x 3. y −x 2 1 cot x 4. y −2 sec x 2 csc x 5. hs d − 2 sin

6. tsxd −3x 1 x 2 cos x 7. y −sec tan

8. y −sin cos

9. f s d −s 2 cos d sin

10. ts d −e stan 11. Hstd −cos2t 12. f sxd −e x sin x 1 cos x 13. f s d − sin

1 1 cos

14. y − cos x 1 2 sin x 15. y − 2 2 tan x 16. f std −cot t e t 17. f swd −1 1 sec w 1 2 sec w 18. y − sin t 1 1 tan t 19. y −t sin t 1 1 t 20. tszd − z sec z 1 tan z 21. f s d − cos sin

22. f std −te t cot t

# CHAPTER 3    Differentiation Rules

23. Show that d dx scsc xd −2csc x cot x. 24. Show that d dx ssec xd −sec x tan x. 25. Show that d dx scot xd −2csc2x. 26. Prove, using the definition of a derivative, that if f sxd −cos x, then f 9sxd −2sin x. 27–30 Find an equation of the tangent line to the curve at the given point. 27. y −sin x 1 cos x, s0, 1d 28. y −x 1 sin x, s, d 29. y −e x cos x 1 sin x, s0, 1d 30. y −1 1 sin x cos x , s, 21d 31. (a) Find an equation of the tangent line to the curve y −2x sin x at the point sy2, d.

(b) Illustrate part (a) by graphing the curve and the tangent line on the same screen. 32. (a) Find an equation of the tangent line to the curve y −3x 1 6 cos x at the point sy3, 1 3d.

(b) Illustrate part (a) by graphing the curve and the tangent line on the same screen. 33. (a) If f sxd −sec x 2 x, find f 9sxd.

(b) Check to see that your answer to part (a) is reasonable by graphing both f and f 9 for | x| , y2. 34. (a) If f sxd −e x cos x, find f 9sxd and f 99sxd.

(b) Check to see that your answers to part (a) are reasonable by graphing f, f 9, and f 99. 35. If ts d −sin

, find t9s d and t99s d. 36. If f std −sec t, find f 0sy4d. 37. (a) Use the Quotient Rule to differentiate the function f sxd −tan x 2 1 sec x

(b) Simplify the expression for f sxd by writing it in terms of sin x and cos x, and then find f 9sxd.

(c) Show that your answers to parts (a) and (b) are equivalent. 38. Suppose f sy3d −4 and f 9sy3d −22, and let tsxd −f sxd sin x and hsxd −scos xdyf sxd. Find

(a) t9sy3d (b) h9sy3d 39–40 For what values of x does the graph of f have a horizontal tangent? 39. f sxd −x 1 2 sin x 40. f sxd −e x cos x ; ; ; ; 41. A mass on a spring vibrates horizontally on a smooth level surface (see the figure). Its equation of motion is xstd −8 sin t, where t is in seconds and x in centimeters.

(a) Find the velocity and acceleration at time t.

(b) Find the position, velocity, and acceleration of the mass at time t −2y3. In what direction is it moving at that time? equilibrium position 42. An elastic band is hung on a hook and a mass is hung on the lower end of the band. When the mass is pulled downward and then released, it vibrates vertically. The equation of motion is s −2 cos t 1 3 sin t, t > 0, where s is measured in centi­meters and t in seconds. (Take the positive direction to be downward.)

(a) Find the velocity and acceleration at time t.

(b) Graph the velocity and acceleration functions.

(c) When does the mass pass through the equilibrium position for the first time?

(d) How far from its equilibrium position does the mass travel?

(e) When is the speed the greatest? 43. A ladder 6 m long rests against a vertical wall. Let be the angle between the top of the ladder and the wall and let x be the distance from the bottom of the ladder to the wall. If the bottom of the ladder slides away from the wall, how fast does x change with respect to when −y3? 44. An object with mass m is dragged along a horizontal plane by a force acting along a rope attached to the object. If the rope makes an angle with the plane, then the magnitude of the force is F −

mg

sin 1 cos

where is a constant called the coefficient of friction.

(a) Find the rate of change of F with respect to .

(b) When is this rate of change equal to 0 ?

(c) If m −20 kg and −0.6, draw the graph of F as a function of and use it to locate the value of for which dFyd −0. Is the value consistent with your answer to part (b)? 45–60 Find the limit. 45. lim xl 0 sin 5x 3x

46. lim xl 0 sin x sin x 47. lim t l 0 sin 3t sin t 48. lim x l 0 sin2 3x ; ;
