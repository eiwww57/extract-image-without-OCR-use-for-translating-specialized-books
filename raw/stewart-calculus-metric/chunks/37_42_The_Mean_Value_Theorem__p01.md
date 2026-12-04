# 4.2 The Mean Value Theorem

The Mean Value Theorem

We will see that many of the results of this chapter depend on one central fact, which is called the Mean Value Theorem.

■ Rolle’s Theorem To arrive at the Mean Value Theorem, we first need the following result.

Rolle’s Theorem Let f be a function that satisfies the following three hypotheses: 1. f is continuous on the closed interval fa, bg. 2. f is differentiable on the open interval sa, bd. 3. fsad −fsbd Then there is a number c in sa, bd such that f9scd −0.

Before giving the proof let’s take a look at the graphs of some typical functions that satisfy the three hypotheses. Figure 1 shows the graphs of four such functions. In each case it appears that there is at least one point sc, fscdd on the graph where the tangent is hori­zontal and therefore f9scd −0. Thus Rolle’s Theorem is plausible.

(b) a | c | b x y

0

(c) a | c¡ | c™ | b x y

0

(d) a | c | b y

x 0

(a) a | c¡ | c™ | b x y

0

FIGURE 1  4.2

Rolle Rolle’s Theorem was first published i 1691 by the French mathematician Michel Rolle (1652–1719) in a book entitled Méthode pour resoudre les egalitez. He was a vocal critic of the methods of his day and attacked calculus as being a “collection of ingenious fallacies.” Later, however, he became convinced of the essential correctness of the methods of calculus. Taking k −4 3, show that the minimum deviation is about 1298 and so the rainbow angle for the secondary rainbow is about 518, as shown in the figure at the left. 4. Show that the colors in the secondary rainbow appear in the opposite order from those in the primary rainbow.

Leonid Andronov / Shutterstock.com 42° 51°

PROOF There are three cases: CASE I f sxd −k, a constant Then f9sxd −0, so the number c can be taken to be any number in sa, bd. CASE II f sxd . f sad for some x in sa, bd [as in Figure 1(b) or (c)] By the Extreme Value Theorem (which we can apply by hypothesis 1), f has a maximum value somewhere in fa, bg. Since fsad −fsbd, it must attain this maximum value at a number c in the open interval sa, bd. Then f has a local maximum at c and, by hypothesis 2, f is differentiable at c. Therefore f9scd −0 by Fermat’s Theorem. CASE III f sxd , f sad for some x in sa, bd [as in Figure 1(c) or (d)] By the Extreme Value Theorem, f has a minimum value in fa, bg and, since fsad −fsbd, it attains this minimum value at a number c in sa, bd. Again f9scd −0 by Fermat’s Theorem. ■

EXAMPLE 1 Let’s apply Rolle’s Theorem to the position function s −fstd of a moving object. If the object is in the same place at two different instants t −a and t −b, then fsad −fsbd. Rolle’s Theorem says that there is some instant of time t −c between a and b when f9scd −0; that is, the velocity is 0. (In particular, you can see that this is true when a ball is thrown directly upward.) n

EXAMPLE 2 Prove that the equation x 3 1 x 2 1 −0 has exactly one real solution. SOLUTION First we use the Intermediate Value Theorem (2.5.10) to show that a solution exists. Let fsxd −x 3 1 x 2 1. Then fs0d −21 , 0 and fs1d −1 . 0. Since f is a polynomial, it is continuous, so the Intermediate Value Theorem states that there is a number c between 0 and 1 such that fscd −0. Thus the given equation has a solution. To show that the equation has no other real solution, we use Rolle’s Theorem and argue by contradiction. Suppose that it had two solutions a and b. Then fsad −0 −fsbd and, since f is a polynomial, it is differentiable on sa, bd and continuous on fa, bg. Thus, by Rolle’s Theorem, there is a number c between a and b such that f9scd −0. But f9sxd −3x 2 1 1 > 1 for all x (since x 2 > 0) so f9sxd can never be 0. This gives a contradiction. Therefore the equation can’t have two real solutions. n

■ The Mean Value Theorem Our main use of Rolle’s Theorem is in proving the following important theorem, which was first stated by another French mathematician, Joseph-Louis Lagrange.

The Mean Value Theorem Let f be a function that satisfies the following hypotheses: 1. f is continuous on the closed interval fa, bg. 2. f is differentiable on the open interval sa, bd. Then there is a number c in sa, bd such that

1 f9scd − fsbd 2 fsad b 2 a or, equivalently, 2 fsbd 2 fsad −f9scdsb 2 ad The Mean Value Theorem is an example of what is called an existence theorem. Like the Intermediate Value Theorem, the Extreme Value Theorem, and Rolle’s Theorem, it guarantees that there exists a number with a certain property, but it doesn’t tell us how to find the number. PS Take cases

Figure 2 shows a graph of the function f sxd −x 3 1 x 2 1 discussed in Example 2. Rolle’s Theorem shows that, no matter how much we enlarge the viewing rectangle, we can never find a second x-intercept.

FIGURE 2 _2 3

_3 2

Before proving this theorem, we can see that it is reasonable by interpreting it geomet­ rically. Figures 3 and 4 show the points Asa, fsadd and Bsb, fsbdd on the graphs of two dif­ferentiable functions. The slope of the secant line AB is

3 mAB −fsbd 2 fsad b 2 a

which is the same expression as on the right side of Equation 1. Since f9scd is the slope of the tangent line at the point sc, fscdd, the Mean Value Theorem, in the form given by Equa­ tion 1, says that there is at least one point Psc, fscdd on the graph where the slope of the tangent line is the same as the slope of the secant line AB. In other words, there is a point P where the tangent line is parallel to the secant line AB. (Imagine a line far away that stays parallel to AB while moving toward AB until it touches the graph for the first time.)

0 x y

a | c | b B{b, f(b)} P{c, f(c)}

A{a, f(a)}

0 x y

c¡ c™ B P¡

A P™

b a

FIGURE 3 FIGURE 4

PROOF We apply Rolle’s Theorem to a new function h defined as the difference between f and the function whose graph is the secant line AB. Using Equation 3 and the point-slope equation of a line, we see that the equation of the line AB can be written as y 2 fsad − fsbd 2 fsad b 2 a sx 2 ad

or as y −fsad 1 fsbd 2 fsad b 2 a sx 2 ad

So, as shown in Figure 5,

4 hsxd −fsxd 2 fsad 2 fsbd 2 fsad b 2 a sx 2 ad

First we must verify that h satisfies the three hypotheses of Rolle’s Theorem. 1. The function h is continuous on fa, bg because it is the sum of f and a firstdegree polynomial, both of which are continuous. 2. The function h is differentiable on sa, bd because both f and the first-degree polynomial are differentiable. In fact, we can compute h9 directly from Equation 4:

h9sxd −f9sxd 2 fsbd 2 fsad b 2 a (Note that fsad and f fsbd 2 fsadgysb 2 ad are constants.) FIGURE 5 0 x y

x h(x) y=ƒ

ƒ A

B

f(a)+ (x-a) f(b)-f(a) b-a a b

3. hsad −fsad 2 fsad 2 fsbd 2 fsad b 2 a sa 2 ad −0

hsbd −fsbd 2 fsad 2 fsbd 2 fsad b 2 a sb 2 ad

−fsbd 2 fsad 2 f fsbd 2 fsadg −0

Therefore hsad −hsbd. Since h satisfies all the hypotheses of Rolle’s Theorem, that theorem says there is a number c in sa, bd such that h9scd −0. Therefore

0 −h9scd −f9scd 2 fsbd 2 fsad b 2 a

and so f9scd − fsbd 2 fsad b 2 a  ■

EXAMPLE 3 To illustrate the Mean Value Theorem with a specific function, let’s consider fsxd −x 3 2 x, a −0, b −2. Since f is a polynomial, it is continuous and differentiable for all x, so it is certainly continuous on f0, 2g and differentiable on s0, 2d. Therefore, by the Mean Value Theorem, there is a number c in s0, 2d such that

fs2d 2 fs0d −f9scds2 2 0d

Now fs2d −6, fs0d −0, and f9sxd −3x 2 2 1, so the above equation becomes

6 −s3c 2 2 1d2 −6c 2 2 2

which gives c 2 −4 3 , that is, c −62ys3 . But c must lie in s0, 2d, so c −2ys3 . Figure 6 illustrates this calculation: the tangent line at this value of c is parallel to the secant line OB.  n

EXAMPLE 4 If an object moves in a straight line with position function s −fstd, then the average velocity between t −a and t −b is

fsbd 2 fsad b 2 a

and the velocity at t −c is f9scd. Thus the Mean Value Theorem (in the form of Equation 1) tells us that at some time t −c between a and b the instantaneous velocity f9scd is equal to that average velocity. For instance, if a car traveled 180 km in 2 hours, then the speedometer must have read 90 kmyh at least once. In general, the Mean Value Theorem can be interpreted as saying that there is a number at which the instantaneous rate of change is equal to the average rate of change over an interval. n

The main significance of the Mean Value Theorem is that it enables us to obtain information about a function from information about its derivative. The next example provides an instance of this principle. Lagrange and the Mean Value Theorem The Mean Value Theorem was first ormulated by Joseph-Louis Lagrange (1736–1813), born in Italy of a French father and an Italian mother. He was a child prodigy and became a professor in Turin at the age of 19. Lagrange made great contributions to number theory, theory of functions, theory of equations, and analytical and celestial mechanics. In particular, he applied calculus to the analysis of the stability of the solar system. At the invitation of Frederick the Great, he succeeded Euler at the Berlin Academy and, when Frederick died, Lagrange accepted King Louis XVI’s invitation to Paris, where he was given apartments in the Louvre and became a professor at the Ecole Polytechnique. Despite all the trappings of luxury and fame, he was a kind and quiet man, living only for science.

FIGURE 6  y=˛-x B

x y

c 2 O

EXAMPLE 5 Suppose that fs0d −23 and f9sxd < 5 for all values of x. How large can fs2d possibly be? SOLUTION We are given that f is differentiable (and therefore continuous) everywhere. In particular, we can apply the Mean Value Theorem on the interval f0, 2g. There exists a number c such that fs2d 2 fs0d −f9scds2 2 0d

so fs2d −fs0d 1 2f9scd −23 1 2f9scd We are given that f9sxd < 5 for all x, so in particular we know that f9scd < 5. Multiplying both sides of this inequality by 2, we have 2f9scd < 10, so fs2d −23 1 2f9scd < 23 1 10 −7 The largest possible value for fs2d is 7. n

The Mean Value Theorem can be used to establish some of the basic facts of differential calculus. One of these basic facts is the following theorem. Others will be discussed in the following sections.

5 Theorem If f9sxd −0 for all x in an interval sa, bd, then f is constant on sa, bd.

PROOF Let x1 and x2 be any two numbers in sa, bd with x1 , x2 . Since f is differentiable on sa, bd, it must be differentiable on sx1, x2d and continuous on fx1, x2g. By applying the Mean Value Theorem to f on the interval fx1, x2g, we get a number c such that x1 , c , x2 and 6 fsx2d 2 fsx1d −f9scdsx2 2 x1d Since f9sxd −0 for all x, we have f9scd −0, and so Equation 6 becomes fsx2d 2 fsx1d −0 or fsx2d −fsx1d Therefore f has the same value at any two numbers x1 and x2 in sa, bd. This means that f is constant on sa, bd. ■

7 Corollary If f9sxd −t9sxd for all x in an interval sa, bd, then f 2 t is constant on sa, bd; that is, fsxd −tsxd 1 c where c is a constant. Corollary 7 says that if two functions have the same derivatives on an interval, then their graphs must be vertical translations of each other there. In other words, the graphs have the same shape, but they could be shifted up or down. PROOF Let Fsxd −fsxd 2 tsxd. Then F9sxd −f9sxd 2 t9sxd −0 for all x in sa, bd. Thus, by Theorem 5, F is constant; that is, f 2 t is constant. ■

NOTE Care must be taken in applying Theorem 5. Let

fsxd − x |x| −H 1 21 if x . 0 if x , 0 The domain of f is D −hx | x ± 0j and f9sxd −0 for all x in D. But f is obviously not a constant function. This does not contradict Theorem 5 because D is not an interval.

EXAMPLE 6 Prove the identity tan21x 1 cot21x −y2. SOLUTION Although calculus isn’t needed to prove this identity, the proof using calculus is quite simple. If fsxd −tan21x 1 cot21x, then

f9sxd − 1 1 1 x 2 2 1 1 1 x 2 −0 for all values of x. Therefore fsxd −C, a constant. To determine the value of C, we put x −1 [because we can evaluate fs1d exactly]. Then C −fs1d −tan21 1 1 cot21 1 − 4 1 4 − 2 Thus tan21x 1 cot21x −y2. n

4.2 Exercises

1. The graph of a function f is shown. Verify that f satisfies the hypotheses of Rolle’s Theorem on the interval f0, 8g. Then estimate the value(s) of c that satisfy the conclusion of Rolle’s Theorem on that interval.

y=ƒ y

x 1

1 0

2. Draw the graph of a function defined on f0, 8g such that f s0d −f s8d −3 and the function does not satisfy the conclusion of Rolle’s Theorem on f0, 8g. 3. The graph of a function t is shown.

y=© y

x 1

1 0

(a) Verify that t satisfies the hypotheses of the Mean Value Theorem on the interval f0, 8g. (b) Estimate the value(s) of c that satisfy the conclusion of the Mean Value Theorem on the interval f0, 8g. (c) Estimate the value(s) of c that satisfy the conclusion of the Mean Value Theorem on the interval f2, 6g.

4. Draw the graph of a function that is continuous on f0, 8g where f s0d −1 and f s8d −4 and that does not satisfy the conclusion of the Mean Value Theorem on f0, 8g. 5–8 The graph of a function f is shown. Does f satisfy the hypotheses of the Mean Value Theorem on the interval f0, 5g? If so, find a value c that satisfies the conclusion of the Mean Value Theorem on that interval. 5. y

0 x 1

1 6. y

1

0 | 1 | x

7. y

1

0 | 1 | x 8. y

0 x 1

1

9–12 Verify that the function satisfies the three hypotheses of Rolle’s Theorem on the given interval. Then find all numbers c that satisfy the conclusion of Rolle’s Theorem. 9. f sxd −2x2 2 4x 1 5, f21, 3g 10. f sxd −x 3 2 2x 2 2 4x 1 2, f22, 2g 11. f sxd −sinsxy2d, fy2, 3y2g 12. f sxd −x 1 1yx, f 1 2 , 2g

13. Let f sxd −1 2 x 2y3. Show that f s21d −f s1d but there is no number c in s21, 1d such that f 9scd −0. Why does this not contradict Rolle’s Theorem? 14. Let f sxd −tan x. Show that f s0d −f sd but there is no number c in s0, d such that f 9scd −0. Why does this not contradict Rolle’s Theorem?
