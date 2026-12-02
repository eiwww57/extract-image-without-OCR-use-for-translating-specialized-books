# 14.2 Limits and Continuity

79. Investigate the family of surfaces z −x 2 1 y 2 1 cxy. In particular, you should determine the transitional values of c for which the surface changes from one type of quadric surface to another.

80. Graph the functions

f sx, yd −sx 2 1 y 2 f sx, yd −esx21y2

f sx, yd −lnsx 2 1 y 2 f sx, yd −sin(sx 2 1 y 2 )

and f sx, yd − 1 sx 2 1 y 2

In general, if t is a function of one variable, how is the graph of

f sx, yd −t(sx 2 1 y 2 )

obtained from the graph of t?

81. (a) Show that, by taking logarithms, the general Cobb- Douglas function P −bL K 12 can be expressed as

ln P K −ln b 1 ln L K

(b) If we let x −lnsLyKd and y −lnsPyKd, the equation in part (a) becomes the linear equation y − x 1 ln b. Use Table 2 (in Example 4) to make a table of values of lnsLyKd and lnsPyKd for the years 1899–1922. Then find the least squares regression line through the points slnsLyKd, lnsPyKdd. (c) Deduce that the Cobb-Douglas production function is P −1.01L0.75K 0.25. ;

; 71–72 Describe how the graph of t is obtained from the graph of f. 71. (a) tsx, yd −f sx, yd 1 2 (b) tsx, yd −2f sx, yd (c) tsx, yd −2f sx, yd (d) tsx, yd −2 2 f sx, yd 72. (a) tsx, yd −f sx 2 2, yd (b) tsx, yd −f sx, y 1 2d (c) tsx, yd −f sx 1 3, y 2 4d

73–74 Graph the function using various domains and viewpoints that give good views of the “peaks and valleys.” Would you say the function has a maxi­mum value? Can you identify any points on the graph that you might consider to be “local maximum points”? What about “local minimum points”? 73. f sx, yd −3x 2 x 4 2 4y 2 2 10xy

74. f sx, yd −xye2x 22y 2

75–76 Graph the function using various domains and viewpoints. Comment on the limiting behavior of the function. What happens as both x and y become large? What happens as sx, yd approaches the origin?

75. f sx, yd − x 1 y x 2 1 y 2 76. f sx, yd − xy x 2 1 y 2

77. Investigate the family of functions f sx, yd −e cx 21y 2 . How does the shape of the graph depend on c ?

78. Investigate the family of surfaces z −sax 2 1 by 2de 2x 22y 2

How does the shape of the graph depend on the numbers a and b ? ;

;

;

;

Limits and Continuity ■ Limits of Functions of Two Variables Let’s compare the behavior of the functions

fsx, yd −sinsx 2 1 y 2d x 2 1 y 2 and tsx, yd −x 2 2 y 2 x 2 1 y 2

as x and y both approach 0 [and therefore the point sx, yd approaches the origin]. 14.2

Tables 1 and 2 show values of fsx, yd and tsx, yd, correct to three decimal places, for points sx, yd near the origin. (Notice that neither function is defined at the origin.)

0.455 0.759 0.829 0.841 0.829 0.759 0.455 0.759 0.959 0.986 0.990 0.986 0.959 0.759 0.829 0.986 0.999 1.000 0.999 0.986 0.829 0.841 0.990 1.000

1.000 0.990 0.841 0.829 0.986 0.999 1.000 0.999 0.986 0.829 0.759 0.959 0.986 0.990 0.986 0.959 0.759 0.455 0.759 0.829 0.841 0.829 0.759 0.455 x y | 1.0 | 0.5 | 0.2 | 0 | 0.2 | 0.5 | 1.0

1.0 0.5 0.2 0 0.2 0.5 1.0 0.000 0.600 0.923 1.000 0.923 0.600 0.000 0.600 0.000 0.724 1.000 0.724 0.000 0.600 0.923 0.724 0.000 1.000 0.000 0.724 0.923 1.000 1.000 1.000

1.000 1.000 1.000 0.923 0.724 0.000 1.000 0.000 0.724 0.923 0.600 0.000 0.724 1.000 0.724 0.000 0.600 0.000 0.600 0.923 1.000 0.923 0.600 0.000 x y | 1.0 | 0.5 | 0.2 | 0 | 0.2 | 0.5 | 1.0

1.0 0.5 0.2 0 0.2 0.5 1.0 Table 1 Values of fsx, yd Table 2 Values of tsx, yd

It appears that as sx, yd approaches (0, 0), the values of fsx, yd are approaching 1 whereas the values of tsx, yd aren’t approaching any particular number. It turns out that these guesses based on numerical evidence are correct, and we write

lim s x, yd l s 0, 0d sinsx 2 1 y 2d x 2 1 y 2 −1 and lim s x, yd l s 0, 0d x 2 2 y 2 x 2 1 y 2 does not exist

In general, we use the notation

lim s x, yd l s a, bd fsx, yd −L

to indicate that the values of fsx, yd approach the number L as the point sx, yd approaches the point sa, bd (staying within the domain of f ). In other words, we can make the values of fsx, yd as close to L as we like by taking the point sx, yd sufficiently close to the point sa, bd, but not equal to sa, bd. A more precise definition follows.

1

lim sx, yd l sa, bd fsx, yd −L if for every number « . 0 there is a corresponding number . 0 such that if sx, yd [ D and 0 , ssx 2 ad2 1 sy 2 bd2 , then | fsx, yd 2 L| , «

Other notations for the limit in Definition 1 are

lim x l a y l b fsx, yd −L and fsx, yd l L as sx, yd l sa, bd

Notice that | fsx, yd 2 L| is the distance between the numbers fsx, yd and L, and ssx 2 ad 2 1 sy 2 bd 2 is the distance between the point sx, yd and the point sa, bd. Thus Definition 1 says that the distance between fsx, yd and L can be made arbitrarily small by Definition Let f be a function of two variables whose domain D includes points arbitrarily close to sa, bd. Then we say that the limit of f sx, yd as sx, yd approaches sa, bd is L and we write

making the distance from sx, yd to sa, bd sufficiently small, but not 0. (Compare to the definition of a limit for a function of a single variable, Definition 2.4.2.) Figure 1 illustrates Definition 1 by means of an arrow diagram. If any small interval sL 2 «, L 1 «d is given around L, then we can find a disk D with center sa, bd and radius . 0 such that f maps all the points in D [except possibly sa, bd] into the interval sL 2 «, L 1 «d.

FIGURE 1 y

0 x z

L L-∑ L+∑

0 f

 D (x, y)

(a, b) ∂

x y z

0 L+∑ L L-∑

(a, b) D∂ S

D∂

FIGURE 2

Another illustration of Definition 1 is given in Figure 2 where the surface S is the graph of f. If « . 0 is given, we can find . 0 such that if sx, yd is restricted to lie in the disk D and sx, yd ± sa, bd, then the corresponding part of S lies between the horizontal planes z −L 2 « and z −L 1 «.

■ Showing That a Limit Does Not Exist For functions of a single variable, when we let x approach a, there are only two possible directions of approach, from the left or from the right. We recall from Chap­ter 2 that if limx l a2 fsxd ± limx l a1 fsxd, then limx l a fsxd does not exist. For functions of two variables, the situation is not as simple because we can let sx, yd approach sa, bd from an infinite number of directions in any manner whatsoever (see Figure 3) as long as sx, yd stays within the domain of f. Definition 1 says that the distance between fsx, yd and L can be made arbitrarily small by making the distance from sx, yd to sa, bd sufficiently small (but not 0). The definition refers only to the distance between sx, yd and sa, bd. It does not refer to the direction of approach. Therefore, if the limit exists, then fsx, yd must approach the same limit no matter how sx, yd approaches sa, bd. Thus one way to show that limsx, yd l sa, bd fsx, yd does not exist is to find different paths of approach along which the function has different limits.

If fsx, yd l L1 as sx, yd l sa, bd along a path C1 and fsx, yd l L2 as sx, yd l sa, bd along a path C2, where L1 ± L2, then limsx, yd l sa, bd fsx, yd does not exist.

EXAMPLE 1 Show that lim s x, yd l s0, 0d x 2 2 y 2 x 2 1 y 2 does not exist. SOLUTION Let fsx, yd −sx 2 2 y 2dysx 2 1 y 2d. First let’s approach s0, 0d along the x-axis. On this path y −0 for every point sx, yd, so the function becomes fsx, 0d −x 2yx 2 −1 for all x ± 0 and thus fsx, yd l 1 as sx, yd l s0, 0d along the x@axis b

a 0 y

x

FIGURE 3 Different paths approaching sa, bd

We now approach along the y-axis by putting x −0. Then fs0, yd −2y 2 y 2 −21 for all y ± 0, so fsx, yd l 21 as sx, yd l s0, 0d along the y@axis (See Figure 4.) Since f has two different limits as sx, yd approaches s0, 0d along two different lines, the given limit does not exist. (This confirms the conjecture we made on the basis of numerical evidence at the beginning of this section.) ■

EXAMPLE 2 If fsx, yd − xy x 2 1 y 2 , does lim sx, ydl s0, 0d fsx, yd exist? SOLUTION If y −0, then fsx, 0d −0yx 2 −0. Therefore fsx, yd l 0 as sx, yd l s0, 0d along the x@axis If x −0, then fs0, yd −0yy 2 −0, so fsx, yd l 0 as sx, yd l s0, 0d along the y@axis

Although we have obtained identical limits along the two axes, that does not show that the given limit is 0. Let’s now approach s0, 0d along another line, say y −x. For all x ± 0,

fsx, xd − x 2 x 2 1 x 2 −1 2

Therefore fsx, yd l 1 2 as sx, yd l s0, 0d along y −x (See Figure 5.) Since we have obtained different limits along different paths, the given limit does not exist. ■

Figure 6 sheds some light on Example 2. The ridge that occurs above the line y −x corresponds to the fact that fsx, yd −1 2 for all points sx, yd on that line except the origin. z y

x

EXAMPLE 3 If fsx, yd − xy 2 x 2 1 y 4 , does lim s x, yd l s0, 0d fsx, yd exist?

SOLUTION With the solution of Example 2 in mind, let’s try to save time by letting sx, yd l s0, 0d along any line through the origin. If the line is not the y-axis, then y −mx, where m is the slope, and

fsx, yd −fsx, mxd − xsmxd2 x 2 1 smxd4 − m 2x 3 x 2 1 m 4x 4 − m 2x 1 1 m 4x 2 y

f(x, y)=_1

x f(x, y)=1

FIGURE 4

y

f(x, y)=0

f(x, y)=0 x y=x

1 2 f(x, y)=

FIGURE 5

FIGURE 6

f sx, yd − xy x 2 1 y 2

So fsx, yd l 0 as sx, yd l s0, 0d along y −mx

We get the same result as sx, yd l s0, 0d along the line x −0. Thus f has the same limiting value along every line through the origin. But that does not show that the given limit is 0, for if we now let sx, yd l s0, 0d along the parabola x −y 2, we have

fsx, yd −fsy 2, yd − sy 2d2 1 y 4 −y 4 | y 2 y 2 | 2y 4 −1 2

so fsx, yd l 1 2 as sx, yd l s0, 0d along x −y 2

Since different paths lead to different limiting values, the given limit does not exist. ■

■ Properties of Limits Just as for functions of one variable, the calculation of limits for functions of two variables can be greatly simplified by the use of properties of limits. The Limit Laws listed in Section 2.3 can be extended to functions of two variables. Assuming that the indicated limits exist, we can state these laws verbally as follows: 1. The limit of a sum is the sum of the limits. 2. The limit of a difference is the difference of the limits. 3. The limit of a constant times a function is the constant times the limit of the function. 4. The limit of a product is the product of the limits. 5. The limit of a quotient is the quotient of the limits (provided that the limit of the denominator is not 0).

In Exercise 54, you are asked to prove the following special limits: 2 | sx, yd l sa, bd x −a | lim | sx, yd l sa, bd y −b | lim | sx, yd l sa, bd c −c | lim

A polynomial function of two variables (or polynomial, for short) is a sum of terms of the form cx my n, where c is a constant and m and n are nonnegative integers. A rational function is a ratio of two polynomials. For instance, psx, yd −x 4 1 5x 3y 2 1 6xy 4 2 7y 1 6

is a polynomial, whereas qsx, yd −2xy 1 1 x 2 1 y 2 is a rational function. The special limits in (2) along with the limit laws allow us to evaluate the limit of any polynomial function p by direct substitution:

3 lim sx, yd l sa, bd psx, yd −psa, bd

Similarly, for any rational function qsx, yd −psx, ydyrsx, yd we have

4 lim sx, yd l sa, bd qsx, yd − lim sx, yd l sa, bd psx, yd rsx, yd −psa, bd rsa, bd −qsa, bd

provided that sa, bd is in the domain of q. 2 | 0 | _2 x z _2 0 _0.5 | 2 | y 0 0.5

FIGURE 7 Figure 7 shows the graph of the function in Example 3. Notice the ridge above the parabola x −y 2.

Sum Law Difference Law Constant Multiple Law

Product Law Quotient Law

EXAMPLE 4 Evaluate lim sx, yd l s1, 2d sx 2y 3 2 x 3y 2 1 3x 1 2yd.

SOLUTION Since fsx, yd −x 2y 3 2 x 3y 2 1 3x 1 2y is a polynomial, we can find the limit by direct substitution:

lim sx, yd l s1, 2d sx 2y 3 2 x 3y 2 1 3x 1 2yd −12 23 2 13 22 1 3 1 1 2 2 −11 ■

EXAMPLE 5 Evaluate lim sx, yd l s22, 3d x 2y 1 1 x 3y2 2 2x if it exists. SOLUTION The function fsx, yd −sx 2y 1 1dysx 3y 2 2 2xd is a rational function and the point s22, 3d is in its domain (the denominator is not 0 there), so we can evaluate the limit by direct substitution:

lim sx, yd l s22, 3d x 2y 1 1 x 3y2 2 2x − s22d2s3d 1 1 s22d3s3d2 2 2s22d −213 68 ■

The Squeeze Theorem also holds for functions of two or more variables. In the next example we find a limit in two different ways: by using the definition of limit and by using the Squeeze Theorem.

EXAMPLE 6 Find lim sx, yd l s0, 0d 3x 2y x 2 1 y 2 if it exists.

SOLUTION 1 As in Example 3, we could show that the limit along any line through the origin is 0. This doesn’t prove that the given limit is 0, but the limits along the parabolas y −x 2 and x −y 2 also turn out to be 0, so we begin to suspect that the limit does exist and is equal to 0. Let « . 0. We want to find . 0 such that if 0 , sx 2 1 y 2 , then Z 3x 2y x 2 1 y 2 2 0 Z , «

that is, if 0 , sx 2 1 y 2 , then 3x 2|y| x 2 1 y 2 , «

But x 2 < x 2 1 y 2 since y 2 > 0, so x 2ysx 2 1 y 2d < 1 and therefore

5 3x 2|y| x 2 1 y 2 < 3|y| −3sy 2 < 3sx 2 1 y 2

Thus if we choose −«y3 and let 0 , sx 2 1 y 2 , , then by (5) we have Z 3x 2y x 2 1 y 2 2 0Z < 3sx 2 1 y 2 , 3 −3S « 3D −« Hence, by Definition 1,

lim sx, yd l s0, 0d 3x 2y x 2 1 y 2 −0

SOLUTION 2 As in Solution 1, Z 3x 2y x 2 1 y 2 Z −3x 2|y| x 2 1 y 2 < 3|y| so 23|y| < 3x 2 y x 2 1 y 2 < 3|y| Now |y| l 0 as y l 0 so lim sx, yd l s0, 0d (23|y|) −0 and lim sx, yd l s0, 0d (3|y|) −0 (using Limit Law 3). Thus, by the Squeeze Theorem,

lim sx, yd l s0, 0d 3x 2y x 2 1 y 2 −0 ■

■ Continuity Recall that evaluating limits of continuous functions of a single variable is easy. It can be accomplished by direct substitution because the defining property of a continuous function is limx l a fsxd −fsad. Continuous functions of two variables are also defined by the direct substitution property.

6 A function f of two variables is called continuous at sa, bd if

lim sx, yd l sa, bd fsx, yd −fsa, bd

We say that f is continuous on D if f is continuous at every point sa, bd in D.

The intuitive meaning of continuity is that if the point sx, yd changes by a small amount, then the value of fsx, yd changes by a small amount. This means that a surface that is the graph of a continuous function has no hole or break. We have already seen that limits of polynomial functions can be evaluated by direct substitution (Equation 3). It follows by the definition of continuity that all polynomials are continuous on R2. Likewise, Equation 4 shows that any rational function is continuous on its domain. In general, using properties of limits, you can see that sums, differences, products, and quotients of continuous functions are continuous on their domains.

EXAMPLE 7 Where is the function fsx, yd −x 2 2 y 2 x 2 1 y 2 continuous? SOLUTION The function f is discontinuous at s0, 0d because it is not defined there. Since f is a rational function, it is continuous on its domain, which is the set D −hsx, yd | sx, yd ± s0, 0dj. ■

EXAMPLE 8 Let tsx, yd−H 0 x 2 2 y 2 x 2 1 y 2 if

if sx, yd ± s0, 0d

sx, yd −s0, 0d

Here t is defined at s0, 0d but t is still discontinuous there because limsx, yd l s0, 0d tsx, yd does not exist (see Example 1). ■ Definition

EXAMPLE 9 Let fsx, yd −H 3x 2y x 2 1 y 2 if sx, yd ± s0, 0d

0 if sx, yd −s0, 0d

We know f is continuous for sx, yd ± s0, 0d since it is equal to a rational function there. Also, from Example 6, we have

lim sx, yd l s0, 0d fsx, yd − lim sx, yd l s0, 0d 3x 2y x 2 1 y 2 −0 −fs0, 0d

Therefore f is continuous at s0, 0d, and so it is continuous on R 2. ■

Just as for functions of one variable, composition is another way of combining two continuous functions to get a third. In fact, it can be shown that if f is a continuous function of two variables and t is a continuous function of a single variable that is defined on the range of f, then the composite function h −t 8 f defined by hsx, yd −ts fsx, ydd is also a contin­uous function.

EXAMPLE 10 Where is the function hsx, yd −e2sx 21y 2d continuous? SOLUTION The function fsx, yd −x 2 1 y 2 is a polynomial and thus is continuous on R2. Because the function tstd −e2t is continuous for all values of t, the composite function

hsx, yd −ts fsx, ydd −e2sx 21y 2d

is continuous on R2. The function h is graphed in Figure 9.

z

y

x  ■

EXAMPLE 11 Where is the function hsx, yd −arctansyyxd continuous? SOLUTION The function fsx, yd −yyx is a rational function and therefore continuous except on the line x −0. The function tstd −arctan t is continuous everywhere. So the composite function

ts fsx, ydd −arctansyyxd −hsx, yd y x z

FIGURE 8 Figure 8 shows the graph of the continuous function in Example 9.

FIGURE 9 The function hsx, yd −e2sx21y2d is continuous everywhere.

is continuous except where x −0. The graph in Figure 10 shows the break in the graph of h above the y-axis.

y x z

 ■

■ Functions of Three or More Variables Everything that we have done in this section can be extended to functions of three or more variables. The notation lim sx, y, zd l sa, b, cd fsx, y, zd −L

means that the values of fsx, y, zd approach the number L as the point sx, y, zd approaches the point sa, b, cd (staying within the domain of f ). Because the distance between two points sx, y, zd and sa, b, cd in R 3 is given by ssx 2 ad 2 1 sy 2 bd 2 1 sz 2 cd 2 , we can write the precise definition as follows: for every number « . 0 there is a corresponding number . 0 such that if sx, y, zd is in the domain of f and 0 , ssx 2 ad 2 1 sy 2 bd 2 1 sz 2 cd 2 , then | fsx, y, zd 2 L| , « The function f is continuous at sa, b, cd if lim sx, y, zd l sa, b, cd fsx, y, zd −fsa, b, cd

For instance, the function fsx, y, zd − 1 x 2 1 y 2 1 z2 2 1 is a rational function of three variables and so is continuous at every point in R 3 except where x 2 1 y 2 1 z2 −1. In other words, it is discontinuous on the sphere with center the origin and radius 1. If we use the vector notation introduced at the end of Section 14.1, then we can write the definitions of a limit for functions of two or three variables in a single compact form as follows.

7 If f is defined on a subset D of Rn, then lim x l a fsxd −L means that for every number « . 0 there is a corresponding number . 0 such that if x [ D and 0 , |x 2 a| , then | fsxd 2 L| , «

Notice that if n −1, then x −x and a −a, and (7) is just the definition of a limit for functions of a single variable (Definition 2.4.2). For the case n −2, we have x −kx, y l, a −ka, b l, and |x 2 a| −ssx 2 ad 2 1 sy 2 bd 2 , so (7) becomes Definition 1. If n −3, then x −kx, y, z l, a −ka, b, c l, and (7) becomes the definition of a limit of a function of three variables. In each case the definition of continuity can be written as

lim x l a fsxd −fsad FIGURE 10 The function hsx, yd −arctansyyxd is discontinuous where x −0.

14.2 Exercises

1. Suppose that limsx, yd l s3, 1d f sx, yd −6. What can you say about the value of f s3, 1d? What if f is continuous? 2. Explain why each function is continuous or discontinuous. (a) The outdoor temperature as a function of longitude, latitude, and time (b) Elevation (height above sea level) as a function of longitude, latitude, and time (c) The cost of a taxi ride as a function of distance traveled and time 3–4 Use a table of numerical values of f sx, yd for sx, yd near the origin to make a conjecture about the value of the limit of f sx, yd as sx, yd l s0, 0d. Then explain why your guess is correct. 3. f sx, yd −x 2y 3 1 x 3y 2 2 5 2 2 xy 4. f sx, yd − 2xy x 2 1 2y 2

5–12 Find the limit. 5. lim sx, ydls3, 2d sx 2y 3 2 4y 2d

6. lim sx, yd l s5, 22d sx 2y 1 3xy 2 1 4d

7. lim sx, yd l s23, 1d x 2y 2 xy 3 x 2 y 1 2 | 8. | lim sx, yd l s2, 21d x 2y 1 xy 2 x 2 2 y 2

9. lim sx, yd l s, y2d y sinsx 2 yd 10. | sx, yd l s3, 2d e s2x2y | lim

11. lim sx, ydls1, 1dS x2y3 2 x3y2 x2 2 y2 D 12. lim sx, yd l s, y2d cos y 2 sin 2y cos x cos y

13–18 Show that the limit does not exist.

13. | sx, yd l s0, 0d | lim y 2 x 2 1 y 2 | 14. | sx, yd l s0, 0d | lim 2xy x 2 1 3y 2

15. lim sx, yd l s0, 0d sx 1 yd2 x 2 1 y 2 | 16. | lim sx, yd l s0, 0d x 2 1 xy 2 x 4 1 y 2

17. lim sx, ydls0, 0d y 2 sin2x x 4 1 y 4 | 18. | sx, yd l s1, 1d | lim y 2 x 1 2 y 1 ln x

19–30 Find the limit, if it exists, or show that the limit does not exist. 19. lim sx, yd l s21, 22d sx 2y 2 xy 2 1 3d3

20. lim sx, yd l s, 1y2d e xy sin xy

21. lim sx, yd l s2, 3d 3x 2 2y 4x 2 2 y 2 | 22. | lim sx, yd l s1, 2d 2x 2 y 4x 2 2 y 2

23. lim sx, ydl s0, 0d xy 2 cos y x 2 1 y 4 | 24. | sx, yd l s0, 0d | lim x 3 2 y 3 x 2 1 xy 1 y 2 25. | sx, ydl s0, 0d | lim x 2 1 y 2 sx 2 1 y 2 1 1 2 1

26. | sx, yd l s0, 0d | lim xy 4 x 2 1 y 8

27. lim sx, y, zd l s6, 1, 22d sx 1 z cossyd

28. | sx, y, zdls0, 0, 0d | lim xy 1 yz x 2 1 y 2 1 z2

29. lim sx, y, zd l s0, 0, 0d xy 1 yz 2 1 xz 2 x 2 1 y 2 1 z 4

30. lim sx, y, zd l s0, 0, 0d x 4 1 y 2 1 z 3 x 4 1 2y 2 1 z

31–34 Use the Squeeze Theorem to find the limit.

31. | sx, yd l s0, 0d xy sin | lim 1 x 2 1 y 2 | 32. | sx, ydl s0, 0d | lim xy sx 2 1 y 2

33. | sx, yd l s0, 0d | lim xy 4 x 4 1 y 4

34. | sx, y, zd l s0, 0, 0d | lim x 2 y 2z 2 x 2 1 y 2 1 z2

35–36 Use a graph of the function to explain why the limit does not exist.

35. lim sx, yd l s0, 0d 2x 2 1 3xy 1 4y 2 3x 2 1 5y 2 36. | sx, yd l s0, 0d | lim xy 3 x 2 1 y6

37–38 Find hsx, yd −ts f sx, ydd and the set of points at which h is continuous. 37. tstd −t 2 1 st , f sx, yd −2x 1 3y 2 6

38. tstd −t 1 ln t, f sx, yd − 1 2 xy 1 1 x 2y 2

39–40 Graph the function and observe where it is discontinuous. Then use the formula to explain what you have observed.

39. f sx, yd −e 1ysx2yd 40. f sx, yd − 1 1 2 x 2 2 y 2

41–50 Determine the set of points at which the function is continuous.

41. Fsx, yd − xy 1 1 e x2y 42. Fsx, yd −coss1 1 x 2 y

43. Fsx, yd −1 1 x 2 1 y 2 1 2 x 2 2 y 2 44. Hsx, yd −e x 1 e y e xy 2 1 ;

;
