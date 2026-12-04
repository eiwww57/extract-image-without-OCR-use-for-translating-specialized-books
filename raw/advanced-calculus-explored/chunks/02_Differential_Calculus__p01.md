# Differential Calculus

Chapter 1

Diﬀerential Calculus

29

This chapter will serve as a review of diﬀerential calculus, which will be used throughout the book, especially in chapter 3. In this chapter, we will also delve into elementary as well as advanced limits, giving a glimpse into the later chapters of the book. We will begin with the epsilon-delta deﬁnition of the limit and transition into the evaluation of limits. After all, what better way is there to start a calculus book other than to deﬁne the limit?

1.1 The Limit

We shall deﬁne the limit as the following (epsilon-delta deﬁnition):

Deﬁnition

Let f (x) be a function deﬁned on the interval (a, b), except possibly at x0, where x0 is in the interval i.e. a < x0 < b then the limit is lim x→x0 f (x) = L if for every number ε > 0 there exists a δ > 0 such that

f (x) −L < ε whenever 0 <|x −x0| < δ (1.1)

For all x.

This is a formalization of the limit which turns our rather informal notion of the limit to a rigorous one. Instead of using broad terms such as f(x) gets "close" to L as x gets "close" to x0, this deﬁnition allows us to rigorously discuss limits.

The theorem originated from the French mathematician and physicist Augustin-Louis Cauchy and was modernized by the German mathematician Karl Weierstrass. This marked an interesting time in the history of mathematics, representing its move towards rigor.

x y

δ δ

x0 ε ε L

Figure 1.1: A visualization of the epsilon-delta deﬁnition of the limit

"...Since Newton the limit had been thought of as a bound which could be approached closer and closer, though not surpassed. By 1800, with the work of L’Huilier and Lacroix on alternating series, the restriction that the limit be onesided had been abandoned. Cauchy systematically translated this reﬁned limit-concept into the algebra of inequalities, and used it in proofs once it had been so translated; thus he gave reality to the oft-repeated eighteenth-century statement that the calculus could be based on limits." - American mathematician Judith Grabinera aGrabiner, Judith V. (March 1983), "Who Gave You the Epsilon? Cauchy and the Origins of Rigorous Calculus" , The American Mathematical Monthly, 90 (3): 185–194, doi:10.2307/2975545, JSTOR 2975545

This formulation will not be used extensively in this book, but is nonetheless widely used in analysis. Speciﬁcally, it is employed heavily in proving the continuity of a function.

Deﬁnition

A function f is said to be continuous at x0 if it is both deﬁned at x0 and its value at x0 equals the limit of f(x) as x approaches x0, i.e.

lim x→x0 f(x) = f(x0)

Consequently, f(x) is said to be continuous on some interval (a, b) if it is continuous for every x0 belonging to that interval.

Let us begin with an easy ﬁrst example!

Example 1: Prove that lim x→0 x2 = 0 using the epsilon-delta deﬁnition of a limit.

Solution In this case both L and x0 are zero. We start by letting ε > 0. According to the (ε, δ) deﬁnition of the limit, if limx→0 x2 = 0 we will need to ﬁnd some other number δ > 0 such that

x2 −0 < ε whenever 0 < |x −0| < δ

Which gives us

x2 < ε whenever 0 < |x| < δ

Starting with the left inequality and taking the square root of both sides we get |x| < √ε

This looks very similar to the right inequality, which drives us to set √ε = δ. We now need to prove that our choice satisﬁes

x2 < ε whenever 0 < |x| < √ε

Starting with the right inequality with the assumption that 0 < |x| < √ε

x2 = |x|2 < √ε 2 = ε

Which gives us

x2 < ε

This is exactly what we needed to show! In conclusion, we have shown that for any ε > 0 we can ﬁnd a δ > 0 such that

x2 −0 < ε whenever 0 < |x −0| < δ

Which proves our original supposition that

lim x→0 x2 = 0

Example 2: Prove that lim x→0 sin (x) x = 1 using the epsilon-delta deﬁnition of a limit.

Solution

To start oﬀ, we will make use of the unit circle to derive some identities. Consider ﬁgure 1.2.

x y

−1 −1 2 1

−1 −1 2 1 2 1

α sin α

cos α tan α

Figure 1.2: The unit circle. Figure generated using TikZ software

Figure 1.3: Points B, C lie on the unit circle

Now, consider ﬁgure 1.3. Using the basics of the unit circle, we can say that point C has a y−coordinate equal to sin x and point A has a y−coordinate equal to tan x. Now, consider triangle △OCB and triangle △OAB where O is the origin. △OCB has area is 1 2 sin x while △OAB has area 1 2 tan x.

Moreover, the area of the sector formed by x is x 2 (x is measured in radians). We now have the inequality

1 | 2 sin x ≤x | 2 ≤1 2 tan x (1.2)

Dividing (1.2) by 1 2 sin x,

1 ≤ x sin x ≤ 1 cos x

Taking the reciprocal,

cos x ≤sin x x ≤1

Since sin x x and cos x are even functions, this inequality holds for any non-zero x on the interval −π 2 , π 2 . This leads us to

sin (x) x −1 < 1 −cos (x) (1.3)

We can then use the trigonometric identity

cos(2x) = 1 −2 sin2 x

To obtain that 1 −cos (x) = 2sin2 x 2 < x2 2 where the inequality holds because of (1.2). (1.3) is then transformed into

sin (x) x −1 < x2 2 (1.4)

We proceed to let δ = √ε which gives us |x −0| < δ = √ε

Plugging back into (1.4),

sin (x) x −1 < x2 2 < √ ε2 2 < ε

Which then proves the limit by showing that for any ε > 0 we can ﬁnd a δ > 0 such that

sin (x) x −1 < ε whenever 0 < |x −0| < δ

1.1.1 L’Hopital’s Rule

Theorem

L’Hopital’s rule is one of the most widely known limit properties. It states that if two functions f and g are diﬀerentiable on an open interval I, with an exception made for a, and the limit of their quotient takes an indeterminate form such as 0 0 or ∞ ∞, the limit of their quotient can be expressed as lim x→a f (x) g (x) = lim x→a f′ (x) g′ (x) Given that g′ (x)̸ = 0 and the RHS exists.

The rule is named after the 17th-century French mathematician Guillaume de L’Hopital. Even though the rule is often attributed to L’Hopital, the theorem was ﬁrst introduced to him in 1694 by the Swiss mathematician Johann Bernoulli. This rule simpliﬁes many limits and sometimes is needed more than once. Again, we can start with an easy problem to get the gist of how to use L’Hopital’s rule.

Example 3: Find the value of lim x→∞xe−x Solution We will ﬁrst need to establish a non-constant denominator. This is because if our denominator is constant, its derivative will be 0. There are two simple choices

e−x 1 x

Or x ex We can see that the latter choice is better as the ﬁrst will produce an even more complicated result when L’Hopital’s rule is applied. Remember, when one key does not work, one must proceed to try another one! As the problems in this book get harder, this idea becomes vital. Going back to our problem,

L = lim x→∞xe−x = lim x→∞ x ex

After applying L’Hopital’s rule we obtain:

L = lim x→∞ 1 ex

Now it is easy to see that

L = lim x→∞xe−x = 0

To numerically "conﬁrm" our result, we can use Wolfram Desktop (Or Mathematica):

In[1]:= Limit[x/E^x, x -> Infinity]

Out[1]= 0

Example 4: Find lim n→∞ 

 1 + 1 n n

e 

 n

Figure 1.4: The graph shows limiting behavior approaching a value near .6

Solution Deﬁne

L = lim n→∞ 

 1 + 1 n n

e 

 n

We then have

ln L = lim n→∞n ln 

  1 + 1 n n

e 

 = lim n→∞ " n2 ln 1 + 1 n −n #

We will proceed to transform the limit into one we can apply L’Hopital’s

rule on, i.e. a fraction with a non-constant denominator:

ln L = lim n→∞ n ln 1 + 1 n −1 1 n

After applying L’Hopital’s we obtain:

ln L = lim n→∞ ln 1 + 1 n −n · 1 n2 1 + 1 n −1 n2 = lim n→∞ ln 1 + 1 n − 1 n+1 −1 n2

Applying L’Hopital’s rule again and simplifying we obtain:

ln L = lim n→∞= − 1 n(n+1)2 2 n3 = −lim n→∞ n3 2n(n + 1)2

We can already see that expanding the denominator would result in a ﬁrst term of 2n3. Thus,

ln L = −1 2

By using the ratio of the coeﬃcients.

=⇒L = 1 √e

Mathematica gives:

In[2]:= Limit[((1 + 1/x)^x/E)^x, x -> Infinity]

Out[2]= 1/Sqrt[E]

1.1.2 More Advanced Limits

Example 5: Deﬁne the Riemann zeta function as ζ(s) = ∞ X n=1 1 ns = 1s + 1 | 1 | 2s + 1 | 3s + 1 4s ... Find lim s→∞ ζ(s) −1 1 s

Figure 1.5: A graph of y = ζ(x) −1 1 x

Solution We know that the ﬁrst term of the zeta function will always be

1 1s = 1

Therefore,

L = lim s→∞ ζ(s) −1 1 s

= lim s→∞ 1 + 1 | 2s + 1 | 3s + 1 4s · · · −1 1 s

= lim s→∞ 1 2s + 1 3s + 1 4s · · · 1 s

We proceed to factor out 1 2s

L = lim s→∞ 1 2 1 + 2 3 s + 2 4 s · · · ! 1 s

As s →∞, all terms inside the parentheses with s as an exponent will approach zero. Therefore,

L = lim s→∞ 1 2 · 1 1 s

Now it is easy to see that

lim s→∞ ζ(s) −1 1 s = 1 2

Testing our result with Mathematica,

In[3]:= (Zeta[x]-1)1/x

Out[3]= 1 2

Example 6: Deﬁne the double factorial, which is usually denoted ! !, as

n! ! = n · (n −2) · (n −4) · · ·

For even numbers, the last number to be multiplied by is 2, while for odd numbers it is 1. For example,

6! ! = 6 · 4 · 2 = 48

5! ! = 5 · 3 · 1 = 15

Find lim n→∞ (2n −1)! ! √n (2n)! ! for n ∈N

Figure 1.6: Using Mathematica’s ListLinePlot function, we can get a graph of the sequence an = (2n−1)!!√n (2n)!!

Solution A double factorial , n! !, can be expressed using normal factorials. The expressions for our case are as follows

(2n)! ! = 2n · n!

(2n −1)! ! = (2n)! 2n · n!

By substituting the above expressions into our limit we obtain:

L = lim n→∞ (2n)! √n (n)!2 ·4n

Now, we will introduce Stirling’s approximation.

Theorem

Stirling’s approximation, or Stirling’s formula, is one of the most common approximations for factorials. The general formula is ln k! = k ln k −k + O(ln k) (1.5)

Where Big O notation indicates that the LHS (Left-hand side) describes the RHS’s (Right-hand side) limiting behavior, i.e. as k →∞. A more precise approximation, which is derived from (1.5), is

n! ∼ √ 2πn n e n (1.6)

Using (1.6) we have:

L = lim n→∞ √ 4πn(2n)2n · e2n e2n · (2πn) · n2n · 22n √n

After simplifying, we are only left with

L = lim n→∞ √ n · 4πn 2πn

= lim n→∞ 2n√π 2πn

=⇒L = 1 √π ≈.56419

We can test our result with Mathematica. Unfortunately, Mathematica is unable to predict a value due to the computational heaviness of the factorial. However, evaluating our sequence for n = 1, 000, 000 gives us ≈.56419, so we can be conﬁdent in our result.

Example 7: Deﬁne the nth Fibonacci number as Fn = Fn−1 +Fn−2 where F1 = F2 = 1. Find lim n→∞ Fn+1 Fn .

Solution We start by noting that through the deﬁnition of the Fibonacci sequence we have Fn+1 = Fn + Fn−1 =⇒Fn+1 Fn = 1 + Fn−1 Fn Deﬁne an = Fn+1 Fn Then,

an = 1 + 1 an−1 Taking the limit of both sides,

lim n→∞an = lim n→∞ 1 + 1 an−1

Since both the limits of the RHS and LHS exist we can let limn→∞an = x to get x = 1 + 1 x x2 −x −1 = 0

Using the quadratic formula and eliminating the negative solution we obtain that

lim n→∞ Fn+1 Fn = 1 + √ 5 2 = φ

Where φ denotes the famous golden ratio. To check our result, we can use Mathematica’s built in Fibonacci sequence function:

In[4]:= Limit[Fibonacci[n+1]/Fibonacci[n],n->Infinity]

Out[4]= 1 2 (1+ √ 5)

1.2 The Derivative

Deﬁnition

The derivative of a function f(x), denoted by f′(x), gives us the instantaneous rate of change at a point (x, f(x)) by using the concept of a limit. This is done by measuring the "slope" over an inﬁnitesimal interval, i.e. [x, x + h].

f′ (x) = lim h→0 f (x + h) −f (x) h

Example 8: What is the derivative of the function f (x) = xn, where n is a constant?

Solution

Many have already memorized the power rule, but let us prove it here. Using the deﬁnition of a derivative,

d dx f (x) = lim h→0 (x + h)n −xn h

We now recall the binomial theorem which states that

(x + a)n = n X

k=0 n k xn−kak

Therefore, d dx f (x) = lim h→0 Pn k=0 n k xn−khk −xn h

By expanding this expression, we can see that the ﬁrst term, xn, cancels out and we are left with

d dx f (x) = lim h→0 nxn−1h + n(n−1) 2! xn−2h2 + . . . h

Which simpliﬁes to

d dx f (x) = lim h→0 nxn−1 + n (n −1) 2! xn−2h1 + . . .

Notice that the degree of h increases. As h →0, all terms but the ﬁrst approach 0. Thus,

d dx f (x) = nxn−1

1.2.1 Product Rule

Theorem

For two diﬀerentiable functions, the derivative of their product can be stated as follows

dxuv = u d | d | dxv + v d dxu

Example 9: Find lim x→0 x sin3 x −1 x2 .

Solution

The easiest way to go about this problem is using Maclaurin series, however we will save that for later chapters. We will attempt a more basic approach by factoring the above expression.

L = lim x→0 x sin3 x −1 x2

= lim x→0 x3 −sin3 x x2 sin3 x !

Now we will attempt to convert this into a product of multiple limits. It is easy to see that x3−sin3 x = (x−sin x)(x2+x sin x+sin2 x). Hence,

L = lim x→0 x −sin x sin3 x · lim x→0 x2 + x sin x + sin2 x x2 !

Both limits are 0 0 cases so we will proceed to apply L’Hopital’s rule.

L = lim x→0 1 −cos x 3 sin2 x cos x · lim x→0 2x + sin x + x cos x + 2 sin x cos x 2x

Applying the rule again to the ﬁrst limit,

L = lim x→0 sin x 6 sin x cos2 x −3 sin3 x

· lim x→0 2x + sin x + x cos x + 2 sin x cos x 2x

One last round to both limits!

L = lim x→0 cos x 6 cos3 x −21 sin2 x cos x

· lim x→0 2 + 2 cos x −x sin x + 2(cos2 x −sin2 x) 2 !

Now the limit is simpliﬁed to an easy plug-in. Our limit is therefore:

L = 1 6 · 3 = 1 2 Evaluating our limit using Mathematica,

In[5]:= Limit[x/Sin[x]^3 - 1/x^2, x -> 0]

Out[5]= 1 2

1.2.2 Quotient Rule

Theorem

Let f(x) = g(x) h(x) where both h and g are diﬀerentiable and h(x)̸ = 0. The derivative of f(x) is then

f′(x) = g′(x)h(x) −h′(x)g(x) [h(x)]2

This rule can be found from the product rule by setting u = g(x) and v = 1 h(x). However, it is helpful to know on its own.

Example 10: Find | dx tan x | d

Solution

We know that tan x = sin x cos x Applying the quotient rule,

(tan x)′ = (sin x)′ cos x −(cos x)′ sin x cos2 x = cos2 x + sin2 x cos2 x

= 1 cos2 x We then have by the deﬁnition of sec x,

d dx tan x = sec2 x

1.2.3 Chain Rule

Theorem

If g(x) is diﬀerentiable at x = a and f(x) is diﬀerentiable at x = g(a), then the derivative of f(g(x)) at x = a is:

d dxf(g(x)) x=a = f′(g(a)) · g′(a)

After a basic review, we now can start delving into more advanced derivatives. Let us get started with an interesting derivative! Example 11: Find the derivative of f (x) = xxx at x = 1.

Solution We will approach this problem using logarithmic diﬀerentiation. We ﬁrst set h (x) = xx and then take the natural logarithm of both

Figure 1.7: Graph of y = xxx

sides, ln h (x) = x ln x

Diﬀerentiating both sides using the chain rule,

h′ (x) h (x) = ln x + 1 →h′ (x) = xx (ln x + 1)

We can now return to our original function and take the natural logarithm of both sides to get:

ln f (x) = xx ln x

Diﬀerentiating both sides,

f′ (x) f (x) = d dx (xx) ln x + xx−1

= xx 1 x + ln2 x + ln x

Plugging in x = 1, f′ (1) 1 = 1 →f′ (1) = 1

Checking with Mathematica,

In[6]:= f[x_]:=xxx f′[1]

Out[6]= 1

Example 12: Evaluate dπ dxπ xπ at x = π

Solution You might be wondering what a πth derivative even is, or if it is even valid mathematically! This notion of generalizing the derivative operator is the basis of an entire branch of mathematics, fractional calculus. The ﬁrst appearance of a fractional derivative is in a letter written to l’Hôpital by the German polymath Gottfried Wilhelm Leibniz in 16951. The theory and foundations of the subject were introduced by the likes of the French mathematician Joseph Liouville in the 19th century. In the late 19th century, the electrical engineer Oliver Heaviside introduced their practical use in electrical transmission line analysis2.

To solve this problem, let’s look at the function f (x) = xa. By the power rule, we can deduce that the ﬁrst derivative is

f′ (x) = axa−1

1Katugampola, Udita N. (15 October 2014). A New Approach To Generalized Fractional Derivatives. Bulletin of Mathematical Analysis and Applications. 6 (4): 1–15. arXiv:1106.0965. Bibcode:2011arXiv1106.0965K. 2Bertram Ross (1977). The development of fractional calculus 1695-1900. Historia Mathematica. 4: 75–89. doi:10.1016/0315-0860(77)90039-8

Applying diﬀerentiation repeatedly gives us a pattern, namely that the nth derivative is

dn dxn xa = a! (a −n) !xa−n

We can extend this deﬁnition using the Gamma function.

Deﬁnition

The Gamma function, usually denoted by Γ(·), extends the domain of the factorial function into C with the exception of non-positive integers.

Γ(n) = (n −1)!

It is mainly deﬁned by a convergent improper integral. However, the product deﬁnition due to Weirstrass is also useda.

Γ (z) = Z ∞

0 tz−1e−tdt = e−γz z ∞ Y

k=1 1 + z k −1 ez/k (1.7)

aDavis, P. J. (1959). Leonhard Euler’s Integral: A Historical Proﬁle of the Gamma Function". American Mathematical Monthly. 66 (10): 849–869. doi:10.2307/2309786. JSTOR 2309786

Deﬁnition

The Euler-Mascheroni constant, usually denoted as γ, is deﬁned as the limiting diﬀerence between the harmonic sum and the natural logarithm:

γ = lim k→∞  −ln k + k X n=1 1 n  ≈0.577216 (1.8)

Note: The partial harmonic sum Pk n=1 1 n is sometimes also written as Hk (Harmonic numbers).

Since the argument of the Gamma function is shifted down by 1, we can rewrite the nth derivative as dn dxn xa = Γ (a + 1) Γ (a −n + 1)xa−n

After plugging in a = n = π we get:

dπ dxπ xπ = Γ (π + 1) Γ (1) x0 = Γ (π + 1) ≈7.188

Where we used Mathematica to obtain the numerical approximation. Unfortunately, Mathematica has no built in fractional derivative function to date.

Example 13: Let f(x) = x x + x x+ x x+.. . Find lim x→∞f′(x).

Solution We will ﬁrst ﬁnd an expression for the derivative and then take the limit. Notice that

f(x) = y = x x + x x+ x x+.. = x x + y

Therefore, xy + y2 = x y2 + xy −x = 0

This is a quadratic equation in y. By the quadratic formula we obtain: y = −x ± √ x2 + 4x 2 Since we know that y > 0 for all x > 0 we will ignore the negative value. Hence, y = −x + √ x2 + 4x 2 To get our desired derivative expression we will diﬀerentiate to get:

dy dx = 1 2 2x + 4 2 √ x2 + 4x −1

= 1 2 x + 2 √ x2 + 4x −1

Taking the limit we obtain:

lim x→∞f′(x) = 1 2 lim x→∞ x + 2 √ x2 + 4x −1

= 1 2 lim x→∞ x + 2 √ x2 + 4x −1 2

= 1 2 lim x→∞ x + 2 p (x + 2)2 −4 ! −1 2

We can see that the denominator tends to x + 2 as x →∞. Our limit is then simply

lim x→∞f′(x) = 1 2 −1 2 = 0

Example 14: Find d2x | dy2 in terms of d2y | dx2 and dy dx.

Solution Deﬁne g(x) = f−1(x)

With g(x) = y. Then by the basic properties of inverse functions we have f(g(x)) = x

Diﬀerentiating both sides with respect to x and using the chain rule, f′(g(x)) · g′(x) = 1

f′(g(x)) = 1 g′(x) Diﬀerentiating once again we get:

f′′(g(x)) · g′(x) = −g′′(x) g′(x) 2

∴f′′(g(x)) = −g′′(x) g′(x) 3

Expressing this in diﬀerent notation,

d2x dy2 = − d2y dx2 dy dx 3

Example 15: Let a > 1 be a constant. What is the minimum value of a where the curves f(x) = ax and g(x) = loga x are tangent?

Solution

We know that f and g are inverses, which means they are reﬂections of each other on the line y = x. Therefore, if they were to be tangent their derivatives have to be both 1. We then have a system of equations

ax1 ln a = 1 x1 ln a = 1 (1)

ax1 = loga x1 (2)

Where (x1, x1) is the point of intersection. (1) and (2) are true since f′ = g′ = 1 at (x1, x1) and f = g at (x1, x1), respectively. Substituting (2) into (1) we obtain:

loga x1 ln a = 1

Using base conversion, ln x1 = 1 x1 = e

Thus, 1 e ln a = 1 e ln a = 1

a = e 1 e

1.3 Exercise Problems

1) Prove the product rule using the limit deﬁnition of the derivative.

2) Prove the chain rule using the limit deﬁnition of the derivative.

3) Prove the quotient rule using logarithmic diﬀerentiation (See Example 11).

4) Find lim n→∞n1/n

5) Evaluate lim x→0+ xx

6) Find lim x→0+ xxx −xx

7) Evaluate lim x→0 x2 sin 1 x + x x√ 1 + x −e

8) Let f′(x) = f−1(x). If f(2019) = 2019, what is f′′(2019)?

9) Evaluate lim k→∞ ln kk k! k

10) Evaluate lim n→∞ 

 4n 3n 2n n 

 1/n

(Bonus question: Generalize it!)

11) Find lim x→∞ x2 2x + 1 sin π x (Hint: See example 2 and use the

squeeze theorem)

Theorem

Let (a, b) be an interval such that x0 ∈(a, b). Let g, f, and h be functions deﬁned on (a, b), except possibly at x0. Suppose that for every x ∈(a, b) not equal to x0, we have:

g(x) ≤f(x) ≤h(x)

Also, suppose that

x→x0 g(x) = lim | lim | x→x0 h(x) = L

Then

lim x→x0 f(x) = L
