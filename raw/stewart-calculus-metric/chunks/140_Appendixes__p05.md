# Appendixes

− 1 f9sbd − 1 f9s f 21sadd  ■ Q T S ° ° B D

° ° P R

O | 1 | A ¨

FIGURE 2

APPENDIX F Proofs of Theorems A47

Concavity Test (a) If f 0sxd . 0 for on an interval I, then the graph of f is concave upward on I. (b) If f 0sxd , 0 for on an interval I, then the graph of f is concave downward on I. Section 4.3

PROOF OF (a) Let a be any number in I. We must show that the curve y −fsxd lies above the tangent line at the point sa, fsadd. The equation of this tangent is

y −fsad 1 f9sadsx 2 ad So we must show that fsxd . fsad 1 f9sadsx 2 ad

whenever x [ I sx ± ad. (See Figure 3.) First let us take the case where x . a. Applying the Mean Value Theorem to f on the interval fa, xg, we get a number c, with a , c , x, such that

1 fsxd 2 fsad −f9scdsx 2 ad

Since f 0 . 0 on I, we know from the Increasing / Decreasing Test that f9 is increasing on I. Thus, since a , c, we have f9sad , f9scd

and so, multiplying this inequality by the positive number x 2 a, we get

2 f9sadsx 2 ad , f9scdsx 2 ad

Now we add fsad to both sides of this inequality:

fsad 1 f9sadsx 2 ad , fsad 1 f9scdsx 2 ad

But from Equation 1 we have fsxd −fsad 1 f9scdsx 2 ad. So this inequality becomes

3 fsxd . fsad 1 f9sadsx 2 ad

which is what we wanted to prove. For the case where x , a we have f9scd , f9sad, but multiplication by the negative number x 2 a reverses the inequality, so we get (2) and (3) as before. ■

In order to give the promised proof of l’Hospital’s Rule, we first need a generalization of the Mean Value Theorem. The following theorem is named after another French mathe­ matician, Augustin-Louis Cauchy (1789–1857).

1 Cauchy’s Mean Value Theorem Suppose that the functions f and t are con­ tinuous on fa, bg and differentiable on sa, bd, and t9sxd ± 0 for all x in sa, bd. Then there is a number c in sa, bd such that

f9scd t9scd − fsbd 2 fsad tsbd 2 tsad See the biographical sketch of Cauchy in Section 2.4. a x f(a)+fª(a)(x-a) ƒ y=ƒ

x y

0

FIGURE 3

Section 4.4

A48 APPENDIX F Proofs of Theorems

Notice that if we take the special case in which tsxd −x, then t9scd −1 and Theo­ rem 1 is just the ordinary Mean Value Theorem. Furthermore, Theorem 1 can be proved in a sim­ilar manner. You can verify that all we have to do is change the function h given by Equation 4.2.4 to the function

hsxd −fsxd 2 fsad 2 fsbd 2 fsad tsbd 2 tsad ftsxd 2 tsadg

and apply Rolle’s Theorem as before.

L’Hospital’s Rule Suppose f and t are differentiable and t9sxd ± 0 on an open interval I that contains a (except possibly at a). Suppose that

lim x l a fsxd −0 and lim x l a tsxd −0

or that lim x l a fsxd −6` and lim x l a tsxd −6` (In other words, we have an indeterminate form of type 0 0 or ``.) Then

lim x l a fsxd tsxd −lim x l a f9sxd t9sxd

if the limit on the right side exists (or is ` or 2`).

PROOF OF L’HOSPITAL’S RULE We are assuming that lim x l a fsxd −0 and lim x l a tsxd −0. Let

L −lim x l a f9sxd t9sxd

We must show that lim x l a fsxdytsxd −L. Define Fsxd −H fsxd 0 if x ± a if x −a Gsxd −H tsxd 0 if x ± a if x −a

Then F is continuous on I since f is continuous on hx [ I | x ± aj and x l a Fsxd −lim | lim | x l a fsxd −0 −Fsad

Likewise, G is continuous on I. Let x [ I and x . a. Then F and G are continuous on fa, xg and differentiable on sa, xd and G9 ± 0 there (since F9 −f9 and G9 −t9). There­ fore, by Cauchy’s Mean Value Theorem, there is a number y such that a , y , x and

G9syd −Fsxd 2 Fsad | F9syd | Gsxd 2 Gsad −Fsxd Gsxd

APPENDIX F Proofs of Theorems A49

Here we have used the fact that, by definition, Fsad −0 and Gsad −0. Now, if we let x l a1, then y l a1 (since a , y , x), so

lim x l a1 fsxd tsxd −lim x l a1 Fsxd Gsxd −lim y l a1 F9syd G9syd −lim y l a1 f9syd t9syd −L

A similar argument shows that the left-hand limit is also L. Therefore

lim x l a fsxd tsxd −L

This proves l’Hospital’s Rule for the case where a is finite. If a is infinite, we let t −1yx. Then t l 01 as x l `, so we have

lim x l ` fsxd tsxd −lim t l 01 fs1ytd ts1ytd

−lim t l 01 f9s1ytds21yt 2d t9s1ytds21yt 2d (by l’Hospital’s Rule for finite a)

−lim t l 01 f9s1ytd t9s1ytd −lim x l ` f9sxd t9sxd  ■

7 Theorem If lim n l ` an −L and the function f is continuous at L, then lim n l ` fsand −fsLd

PROOF Let « . 0 be given. Since f is continuous at L, we have lim x lL fsxd −fsLd. Thus there exists  . 0 such that 1 if 0 , |x 2 L| ,  then | fsxd 2 fsLd| , « Now, since lim n l` an −L and  is a positive number, there exists an integer N such that 2 if n . N then |an 2 L| ,  Combining (1) and (2), we have if n . N then | fsand 2 fsLd| , « so by Definition 11.1.2, lim n l` fsand −fsLd. ■

In order to prove Theorem 11.8.4, we first need the following results.

Theorem 1. If a power series cnx n converges when x −b (where b ± 0), then it converges whenever |x| , |b|. 2. If a power series cnx n diverges when x −d (where d ± 0), then it diverges whenever |x| . |d|. Section 11.1

Section 11.8

A50 APPENDIX F Proofs of Theorems

PROOF OF 1 Suppose that cnb n converges. Then, by Theorem 11.2.6, we have lim n l ` cnb n −0. According to Definition 11.1.2 with « −1, there is a positive integer N such that |cnb n| , 1 whenever n > N. Thus, for n > N, we have |cnx n| −Z cnb nx n b n Z −|cnb n|Z x b Z n , Z x b Z n

If |x| , |b|, then |xyb| , 1, so |xyb| n is a convergent geometric series. Therefore, by the Direct Comparison Test, the series ` n−N |cnx n| is convergent. Thus the series cnx n is absolutely convergent and therefore convergent. ■

PROOF OF 2 Suppose that cnd n diverges. If x is any number such that |x| . |d|, then cnx n cannot converge because, by part 1, the convergence of cnx n would imply the convergence of cnd n. Therefore cnx n diverges whenever |x| . |d|. ■

Theorem For a power series cnxn there are only three possibilities: (i) The series converges only when x −0. (ii) The series converges for all x. (iii) There is a positive number R such that the series converges if |x| , R and diverges if |x| . R.

PROOF Suppose that neither case (i) nor case (ii) is true. Then there are nonzero numbers b and d such that cnx n converges for x −b and diverges for x −d. There­ fore the set S −hx | cnx n convergesj is not empty. By the preceding theorem, the series diverges if |x| . |d|, so |x| < |d| for all x [ S. This says that |d| is an upper bound for the set S. Thus, by the Completeness Axiom (see Section 11.1), S has a least upper bound R. If |x| . R, then x Ó S, so cnx n diverges. If |x| , R, then |x| is not an upper bound for S and so there exists b [ S such that b . |x|. Since b [ S, cnx n converges, so by the preceding theorem cnx n converges. ■

We are now ready to prove Theorem 11.8.4.

4 Theorem For a power series cnsx 2 adn there are only three possibilities: (i) The series converges only when x −a. (ii) The series converges for all x. (iii) There is a positive number R such that the series converges if |x 2 a| , R and diverges if |x 2 a| . R.

PROOF If we make the change of variable u −x 2 a, then the power series becomes cnu n and we can apply the preceding theorem to this series. In case (iii) we have convergence for |u| , R and divergence for |u| . R. Thus we have convergence for |x 2 a| , R and divergence for |x 2 a| . R. ■

APPENDIX F Proofs of Theorems A51

Clairaut’s Theorem Suppose f is defined on a disk D that contains the point sa, bd. If the functions fxy and fyx are both continuous on D, then fxysa, bd −fyxsa, bd. Section 14.3

PROOF For small values of h, h ± 0, consider the difference

Dshd −f fsa 1 h, b 1 hd 2 fsa 1 h, bdg 2 f fsa, b 1 hd 2 fsa, bdg Notice that if we let tsxd −fsx, b 1 hd 2 fsx, bd, then Dshd −tsa 1 hd 2 tsad By the Mean Value Theorem, there is a number c between a and a 1 h such that

tsa 1 hd 2 tsad −t9scdh −hf fxsc, b 1 hd 2 fxsc, bdg Applying the Mean Value Theorem again, this time to fx, we get a number d between b and b 1 h such that

fxsc, b 1 hd 2 fxsc, bd −fxysc, ddh

Combining these equations, we obtain

Dshd −h 2fxysc, dd

If h l 0, then sc, dd l sa, bd, so the continuity of fxy at sa, bd gives

lim h l 0 Dshd h 2 − lim sc, dd l sa, bd fxysc, dd −fxysa, bd

Similarly, by writing

Dshd −f fsa 1 h, b 1 hd 2 fsa, b 1 hdg 2 f fsa 1 h, bd 2 fsa, bdg

and using the Mean Value Theorem twice and the continuity of fyx at sa, bd, we obtain

lim h l 0 Dshd h 2 −fyxsa, bd

It follows that fxysa, bd −fyxsa, bd. ■

8 Theorem If the partial derivatives fx and fy exist near sa, bd and are continu­ ous at sa, bd, then f is differentiable at sa, bd. Section 14.4

PROOF Let Dz −fsa 1 Dx, b 1 Dyd 2 fsa, bd

According to Definition 14.4.7, to prove that f is differentiable at sa, bd we have to show that we can write Dz in the form

Dz −fxsa, bd Dx 1 fysa, bd Dy 1 «1 Dx 1 «2 Dy

where «1 and «2 l 0 as sDx, Dyd l s0, 0d.

A52 APPENDIX F Proofs of Theorems

Referring to Figure 4, we write

1 Dz −f fsa 1 Dx, b 1 Dyd 2 fsa, b 1 Dydg 1 f fsa, b 1 Dyd 2 fsa, bdg

x y

0 R (a, √) (a, b+Îy) (a+Îx, b+Îy) (u, b+Îy)

(a, b)

Observe that the function of a single variable

tsxd −fsx, b 1 Dyd is defined on the interval fa, a 1 Dxg and t9sxd −fxsx, b 1 Dyd. If we apply the Mean Value Theorem to t, we get tsa 1 Dxd 2 tsad −t9sud Dx

where u is some number between a and a 1 Dx. In terms of f, this equation becomes

fsa 1 Dx, b 1 Dyd 2 fsa, b 1 Dyd −fxsu, b 1 Dyd Dx

This gives us an expression for the first part of the right side of Equation 1. For the second part we let hsyd −fsa, yd. Then h is a function of a single variable defined on the interval fb, b 1 Dyg and h9syd −fysa, yd. A second application of the Mean Value Theorem then gives hsb 1 Dyd 2 hsbd −h9svd Dy

where v is some number between b and b 1 Dy. In terms of f, this becomes

fsa, b 1 Dyd 2 fsa, bd −fysa, vd Dy

We now substitute these expressions into Equation 1 and obtain

Dz −fxsu, b 1 Dyd Dx 1 fysa, vd Dy

−fxsa, bd Dx 1 f fxsu, b 1 Dyd 2 fxsa, bdg Dx 1 fysa, bd Dy

− 1 f fysa, vd 2 fysa, bdg Dy

−fxsa, bd Dx 1 fysa, bd Dy 1 «1 Dx 1 «2 Dy

where «1 −fxsu, b 1 Dyd 2 fxsa, bd «2 −fysa, vd 2 fysa, bd

Since su, b 1 Dyd l sa, bd and sa, vd l sa, bd as sDx, Dyd l s0, 0d and since fx and fy are continuous at sa, bd, we see that «1 l 0 and «2 l 0 as sDx, Dyd l s0, 0d. Therefore f is differentiable at sa, bd. ■ FIGURE 4

APPENDIX G The Logarithm Defined as an Integral A53

The Logarithm Defined as an Integral

Our treatment of exponential and logarithmic functions until now has relied on our intu­ ition, which is based on numerical and visual evidence. (See Sections 1.4, 1.5, and 3.1.) Here we use the Fundamental Theorem of Calculus to give an alternative treatment that provides a surer footing for these functions. Instead of starting with b x and defining logb x as its inverse, this time we start by defining ln x as an integral and then define the exponential function as its inverse. You should bear in mind that we do not use any of our previous definitions and results con­ cerning exponential and logarithmic functions.

■ The Natural Logarithm We first define ln x as an integral.

1 The natural logarithmic function is the function defined by

ln x −y | 1 1 | x t dt x . 0

The existence of this function depends on the fact that the integral of a continuous function always exists. If x . 1, then ln x can be interpreted geometrically as the area under the hyperbola y −1yt from t −1 to t −x. (See Figure 1.) For x −1, we have

ln 1 −y | 1 1 | 1 t dt −0

For 0 , x , 1, ln x −y | 1 1 | x | t dt −2y | x 1 | 1 t dt , 0

and so ln x is the negative of the area shown in Figure 2.

EXAMPLE 1 (a) By comparing areas, show that 1 2 , ln 2 , 3 4. (b) Use the Midpoint Rule with n −10 to estimate the value of ln 2. SOLUTION (a) We can interpret ln 2 as the area under the curve y −1yt from 1 to 2. From Fig­ ure 3 we see that this area is larger than the area of rectangle BCDE and smaller than the area of trapezoid ABCD. Thus we have

1 | 2 1 , ln 2 , 1 1 | 2(1 1 1 | 2)

1 2 , ln 2 , 3 4

(b) If we use the Midpoint Rule with fstd −1yt, n −10, and Dt −0.1, we get

ln 2 −y | 1 1 | 2 t dt < s0.1df fs1.05d 1 fs1.15d 1 ∙∙∙1 fs1.95dg −s0.1dS 1 1.05 1 1 1.15 1 ∙∙∙1 1 1.95D < 0.693  ■ G

y=1 t

0 y

1 x t area=ln x

FIGURE 1

FIGURE 2 y=1 t

0 y

1 x t area=_ln x

FIGURE 3 y=1 t

0 y

1 | 2 | t A

B C D E Definition

A54 APPENDIX G The Logarithm Defined as an Integral

Notice that the integral that defines ln x is exactly the type of integral discussed in Part 1 of the Fundamental Theorem of Calculus (see Section 5.3). In fact, using that theo­ rem, we have dx y | d | 1 1 | x | t dt −1 x and so

2 d dx sln xd −1 x

We now use this differentiation rule to prove the following properties of the logarithm function.

3 Laws of Logarithms If x and y are positive numbers and r is a rational num­ ber, then 1. lnsxyd −ln x 1 ln y 2. lnS x yD −ln x 2 ln y 3. lnsx rd −r ln x

PROOF 1. Let fsxd −lnsaxd, where a is a positive constant. Then, using Equation 2 and the Chain Rule, we have f9sxd −1 | ax d | dx saxd −1 | ax a −1 x Therefore fsxd and ln x have the same derivative and so they must differ by a constant:

lnsaxd −ln x 1 C

Putting x −1 in this equation, we get ln a −ln 1 1 C −0 1 C −C. Thus

lnsaxd −ln x 1 ln a

If we now replace the constant a by any number y, we have

lnsxyd −ln x 1 ln y

2. Using Law 1 with x −1yy, we have

ln 1 y 1 ln y −lnS 1 y yD −ln 1 −0 and so ln 1 y −2ln y

Using Law 1 again, we have lnS x yD −lnSx 1 yD −ln x 1 ln 1 y −ln x 2 ln y

The proof of Law 3 is left as an exercise. ■

APPENDIX G The Logarithm Defined as an Integral A55

In order to graph y −ln x, we first determine its limits:

4 (a) lim x l ` ln x −` (b) lim xl 01 ln x −2`

PROOF (a) Using Law 3 with x −2 and r −n (where n is any positive integer), we have lns2nd −n ln 2. Now ln 2 . 0, so this shows that lns2nd l ` as n l `. But ln x is an increasing function since its derivative 1yx . 0. Therefore ln x l ` as x l `. (b) If we let t −1yx, then t l ` as x l 01. Thus, using (a), we have

lim x l 01 ln x −lim t l ` lnS 1 tD −lim t l ` s2ln td −2` ■

If y −ln x, x . 0, then

dy dx −1 x . 0 and d 2y dx 2 −2 1 x 2 , 0

which shows that ln x is increasing and concave downward on s0, `d. Putting this infor­ mation together with (4), we draw the graph of y −ln x in Figure 4. Since ln 1 −0 and ln x is an increasing continuous function that takes on arbitrarily large values, the Intermediate Value Theorem shows that there is a number where ln x takes on the value 1. (See Figure 5.) This important number is denoted by e.

5 e is the number such that ln e −1.

We will show (in Theorem 19) that this definition is consistent with our previous defi­ nition of e.

■ The Natural Exponential Function Since ln is an increasing function, it is one-to-one and therefore has an inverse function, which we denote by exp. Thus, according to the definition of an inverse function,

6 | expsxd −y | &? | ln y −x

and the cancellation equations are

7 | expsln xd −x | and | ln | sexp xd −x

In particular, we have

exps0d −1 since ln 1 −0 exps1d −e since ln e −1

We obtain the graph of y −exp x by reflecting the graph of y −ln x about the line 0 y

x 1 y=ln x

FIGURE 4

0 y 1

1 | e | x

y=ln x

FIGURE 5

f 21sxd −y | &? | f syd −x

f 21s f sxdd −x f s f 21sxdd −x Definition

A56 APPENDIX G The Logarithm Defined as an Integral

y −x. (See Figure 6.) The domain of exp is the range of ln, that is, s2`, `d; the range of exp is the domain of ln, that is, s0, `d. If r is any rational number, then the third law of logarithms gives

lnse rd −r ln e −r

Therefore, by (6), expsrd −e r

Thus expsxd −e x whenever x is a rational number. This leads us to define e x, even for irrational values of x, by the equation

e x −expsxd

In other words, for the reasons given, we define e x to be the inverse of the function ln x. In this notation (6) becomes

8 | e x −y | &? | ln y −x

and the cancellation equations (7) become

9 | eln x −x | x . 0

10 | lnse xd −x | for all x

The natural exponential function fsxd −e x is one of the most frequently occurring functions in calculus and its applications, so it is important to be familiar with its graph (Figure 7) and its properties (which follow from the fact that it is the inverse of the natu­ ral logarithmic function).

Properties of the Exponential Function The exponential function fsxd −ex is an increasing continuous function with domain R and range s0, `d. Thus ex . 0 for all x. Also lim x l2` e x −0 lim x l ` e x −` So the x-axis is a horizontal asymptote of fsxd −e x.

We now verify that f has the other properties expected of an exponential function.

11 Laws of Exponents If x and y are real numbers and r is rational, then 1. e x1y −e xe y 2. e x2y −e x e y 3. se xdr −e rx y

1

0 x y=x

y=ln x y=exp x

1

FIGURE 6

y=´

x 0 1 y

1

FIGURE 7 The natural exponential function

APPENDIX G The Logarithm Defined as an Integral A57

PROOF OF LAW 1 Using the first law of logarithms and Equation 10, we have

lnse xe yd −lnse xd 1 lnse yd −x 1 y −lnse x1yd

Since ln is a one-to-one function, it follows that e xe y −e x1y. Laws 2 and 3 are proved similarly (see Exercises 6 and 7). As we will soon see, Law 3 actually holds when r is any real number. ■

We now prove the differentiation formula for e x.

12 d dx se xd −e x

PROOF The function y −e x is differentiable because it is the inverse function of y −ln x, which we know is differentiable with nonzero derivative. To find its deriva­ tive, we use the inverse function method. Let y −e x. Then ln y −x and, differentiating this latter equation implicitly with respect to x, we get

1 y dy dx −1

dy dx −y −e x ■

■ General Exponential Functions If b . 0 and r is any rational number, then by (9) and (11),

b r −se ln bdr −e r ln b

Therefore, even for irrational numbers x, we define

13 b x −e x ln b

Thus, for instance,

2 s3 −e s3 ln 2 < e1.20 < 3.32

The function fsxd −b x is called the exponential function with base b. Notice that b x is positive for all x because e x is positive for all x. Definition 13 allows us to extend one of the laws of logarithms. We already know that lnsb rd −r ln b when r is rational. But if we now let r be any real number we have, from Definition 13,

ln b r −lnse r ln bd −r ln b

Thus

14 | ln b r −r ln b | for any real number r

A58 APPENDIX G The Logarithm Defined as an Integral

The general laws of exponents follow from Definition 13 together with the laws of exponents for e x.

15 Laws of Exponents If x and y are real numbers and a, b . 0, then 1. b x1y −b xb y 2. b x2y −b xyb y 3. sb xdy −b xy 4. sabdx −a xb x

PROOF 1. Using Definition 13 and the laws of exponents for e x, we have

b x1y −e sx1yd ln b −e x ln b 1 y ln b −e x ln be y ln b −b xb y

3. Using Equation 14 we obtain

sb xdy −e y lnsb xd −eyx ln b −e xy ln b −b xy

The remaining proofs are left as exercises. ■

The differentiation formula for exponential functions is also a consequence of Defi­ni- ­tion 13:

16 d dx sb xd −b x ln b

PROOF

d dx sb xd −d dx se x ln bd −e x ln b d dx sx ln bd −b x ln b ■

If b . 1, then ln b . 0, so sdydxd b x −b x ln b . 0, which shows that y −b x is increasing (see Figure 8). If 0 , b , 1, then ln b , 0 and so y −b x is decreasing (see Figure 9).

■ General Logarithmic Functions If b . 0 and b ± 1, then fsxd −b x is a one-to-one function. Its inverse function is called the logarithmic function with base b and is denoted by log b. Thus

17 logb x −y &? by −x

In particular, we see that

loge x −ln x x lim b®=`, lim b®=0 x | _` | x | ` 0 y

1

FIGURE 9 y −b x, 0 , b , 1 x lim b®=0, lim b®=` x | _` | x | ` 0 y

1

FIGURE 8 y −b x, b . 1

APPENDIX G The Logarithm Defined as an Integral A59

The laws of logarithms are similar to those for the natural logarithm and can be deduced from the laws of exponents (see Exercise 10). To differentiate y −logb x, we write the equation as b y −x. From Equation 14 we have y ln b −ln x, so logb x −y −ln x ln b

Since ln b is a constant, we can differentiate as follows:
