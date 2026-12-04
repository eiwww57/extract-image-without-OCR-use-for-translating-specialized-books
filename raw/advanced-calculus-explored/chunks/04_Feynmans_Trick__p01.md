# Feynman's Trick

Chapter 3

Feynman’s Trick

101

3.1 Introduction

A straightforward but extremely eﬀective technique, diﬀerentiation under the integral sign is simply a clever use of Leibniz’s integral rule. In mathematical pop culture, it is often labeled as "Feynman’s trick" after the late American physicist Richard Feynman (1918-1988). Feynman said this in discussing his "trick":

One thing I never did learn was contour integration. I had learned to do integrals by various methods shown in a book that my high school physics teacher Mr. Bader had given me. The book also showed how to diﬀerentiate parameters under the integral sign - It’s a certain operation. It turns out that’s not taught very much in the universities; they don’t emphasize it. But I caught on how to use that method, and I used that one damn tool again and again. So because I was self-taught using that book, I had peculiar methods of doing integrals. The result was that, when guys at MIT or Princeton had trouble doing a certain integral, it was because they couldn’t do it with the standard methods they had learned in school. If it was contour integration, they would have found it; if it was a simple series expansion, they would have found it. Then I come along and try diﬀerentiating under the integral sign, and often it worked. So I got a great reputation for doing integrals, only because my box of tools was diﬀerent from everybody else’s, and they had tried all their tools on it before giving the problem to me.

The last sentence perhaps best summarizes not only the purpose of this chapter but the entire book as well. Often in engineering and the mathematical sciences, peculiar and nonstandard integrals arise. And unfortunately, few resources are available for solving such integrals! The goal of this book is to provide the reader with a plethora of techniques and methods to go about such problems. So, with

that in mind, let us get started!

Theorem

Let f(x, α) be a diﬀerentiable function in α with ∂ ∂αf continuous. Then the following equality holds:

d dα Z b

a f(x, α) dx = Z b

a ∂ ∂αf(x, α) dx

See footnote for a rigorous justiﬁcation of the above theorem1.

3.2 Direct Approach

In this method, an integral f(α) is deﬁned with the parameter α such that when the integral is diﬀerentiated, a standard integral is found. After deriving a closed form for f′(α), one integrates the closed form and obtains an expression for f(α), of course with a +C at the end.

After an expression is derived for f(α), an initial is needed to determine the added constant ”C”. In most integrals, α = 0 or α = ∞is easy or even trivial to compute and therefore chosen as an initial condition.

Now, what does this look like? Let us take a look at a well-known example.

Example 1: Find the value of Z ∞

0 sin2 x x2 dx 1Hijab, O. Introduction to Calculus and Classical Analysis. New York: Springer-Verlag, p. 189, 1997.

Figure 3.1: Graph of y = sin2 x x2

Solution

We ﬁrst use IBP with u = sin2 x and dv = dx x2 .

I = Z ∞

0 sin2 x x2 dx = " −sin2 x x #∞

0 + Z ∞

0 2 sin x cos x x dx

= 0 + Z ∞

0 sin 2x x dx

Substituting 2x →x,

I = Z ∞

0 sin x x dx

This is the famous Dirichlet integral, named after the German mathematician Peter Dirichlet. Now, consider an integral of the

form

f(α) = Z ∞

0 e−αx sin x x dx

Where α ≥0. Our original integral is I = f(0). Diﬀerentiating under the integral sign,

f′(α) = − Z ∞

0 e−αx sin x dx

= − 1 1 + α2

Where we used IBP to get our last result. We can now integrate to get an expression for f(α),

f(α) = − Z 1 1 + α2 dα = −arctan α + C

We know that lim α→∞f(α) = 0 =⇒C = π 2

Hence f(α) = π 2 −arctan α

Plugging in our desired value,

f(0) = π 2

This example serves as a perfect example of thinking outside the box!

Example 2: Evaluate Z ∞

0 x ln x3+1 x3 1 + x3 dx

Figure 3.2: Graph of y = x ln x3+1 x3 1+x3

Solution

Let

f(α) = Z ∞

0 x ln x3+α x3 1 + x3 dx

= Z ∞

0 x ln x3 + α −ln x3 1 + x3 dx

Diﬀerentiating under the integral sign,

f′(α) = Z ∞

0 x x3 + α (1 + x3)dx

The substitution u = x3, dx = du 3u 2 3 gives

f′(α) = 1 3 Z ∞

0 du u 1 3 (α + u)(1 + u) Using the method of partial fractions,

f′(α) = 1 3α −3 "Z ∞

0 du u 1 3 (1 + u) − Z ∞

0 du u 1 3 (α + u) # (3.1)

We can use the fact that

Z ∞

0 du u 1 3 (u + α) = 2π α 1 3 √ 3

The proof is left as an exercise to the reader (Hint: Make the substitution y = u 1 3 and then use the method of partial fractions). Plugging in that result into (3.1) gives:

f′(α) = 1 3α −3 " 2π √ 3 − 2π α 1 3 √ 3 #

Simplifying algebraically,

f′(α) = 2π 3 √ 3 1 α 1 | 3 + α | 2 | 3 + α ! (3.2)

Since f(0) = 0, we can take the deﬁnite integral of (3.2) from 0 to 1 to get our desired integral, f(1).

f(1) = Z 1

0 f′(α) dα

= 2π 3 √ 3 Z 1

0 dα α 1 | 3 + α | 2 | 3 + α

= 2π 3 √ 3 Z 1

0 dα

α 1 3 α 2 | 3 + α | 1 | 3 + 1

The substitution u = α 1 3 , dα = 3u2 du yields:

f(1) = 2π √ 3 Z 1

0 u u2 + u + 1du

= 2π √ 3 "Z 1

0 2u + 1 2(u2 + u + 1)du − Z 1

0 du 2(u2 + u + 1) #

Both integrals can be easily evaluated (The ﬁrst by the substitution y = u2 + u + 1, dy = (2u + 1) du and the second by completing the square). Therefore,

f(1) = 2π √ 3 " ln 3 2 −π √ 3 18 #

= π √ 3 ln 3 3 −π2 9

Example 3: Evaluate Z π 2

−π 2 ln (1 + α sin x) sin x dx for |α| < 1.

Solution Deﬁne

f(α) = Z π 2

−π 2 ln (1 + α sin x) sin x dx

We then have

Figure 3.3: Case when α = .5

f′(α) = Z π 2

−π 2 1 1 + α sin xdx

A standard substitution here is the half angle tangent substitution, u = tan x 2 , dx = 2 u2+1du. This lets us express sin x as

sin(x) = 2u 1 + u2

Thus,

f′(α) = Z 1

−1 2 u2 + 2αu + 1du

= 2 Z 1

−1 du ( √ 1 −α2)2 + (u + α)2

This integral is in the form:

Z b

a dx x2 + d2 = " 1 d arctan x d #b

a

Therefore,

f′(α) = 2 Z 1

−1 du ( √ 1 −α2)2 + (u + α)2

= " 2 √ 1 −α2 arctan u + α √ 1 −α2 #1

−1

After a tedious round of algebra and simpliﬁcation, we obtain:

f′(α) = π √ 1 −α2

Thus,

f(α) = Z f′(α) dα

= Z π √ 1 −α2 dα

= π arcsin α + C

Notice that

f(0) = Z π 2

−π 2 ln 1 sin xdx = 0

=⇒C = 0

Therefore,

f(α) = Z π 2

−π 2 ln (1 + α sin x) sin x dx = π arcsin α

Example 4: Find Z ∞

1 ln(ln x) xα dx for α > 1.

Figure 3.4: Graph of y = ln(ln x) xα for α = 2

Solution

Let f(α) = Z ∞

1 ln(ln x) xα+1 dx

Substituting y = ln x, dy = dx x ,

f(α) = Z ∞

0 ln y eαy dy We used α+1 instead of α to make the aforementioned substitution much cleaner. This is one of many examples where the parameter choice is not immediately obvious, and some vision is required. Now, we can diﬀerentiate under the integral sign to get

f′(α) = − Z ∞

0 ye−αy ln y dy

By applying IBP with u = −y ln y, dv = e−αydy we get:

f′(α) = " y ln ye−αy α #∞

0 −1 α Z ∞

0 e−αy ln y + e−αydy

We ﬁrst need to evaluate the ﬁrst expression:

B = " y ln ye−αy α #∞

0 = lim y→∞ y ln y eαyα −lim y→0 " ln y eαyα y #

This is an ∞ ∞case in both limits, so we can apply L’Hopital’s rule:

B = lim y→∞ ln y + 1 α2eαy −lim y→0 1 y α2yeαy−αeαy y2

= lim y→∞ ln y + 1 α2eαy −lim y→0 y α2yeαy −αeαy

The latter limit can be easily evaluated to equal 0, but the ﬁrst limit needs one more round of L’Hopital’s rule as it is still a ∞ ∞sit-

uation:

B = lim y→∞ 1 y α3eαy

= lim y→∞ 1 α3yeαy = 0

Therefore,

f′(α) = 0 −1 α Z ∞

0 e−αy ln y + e−αydy

= −1 α Z ∞

0 e−αy ln y dy + Z ∞

0 e−αy dy

The ﬁrst integral is simply f(α) and the latter integral is a standard integral. We then get the diﬀerential equation

f′(α) = −f(α) α −1 α2

We can rearrange the above diﬀerential equation and multiply both sides by α to obtain:

αf′(α) + f(α) = −1 α

d dααf(α) = −1 α

Integrating both sides,

αf(α) = −ln α + C

f(α) = −ln α + C α

Since f(α) = Z ∞

0 e−αy ln y dy

A standard value would be f(1) = −γ. Thus,

f(α) = −ln α + γ α

∴ Z ∞

1 ln(ln x) xα dx = f(α −1) = −ln(α −1) + γ α −1

Example 5: Evaluate Z ∞

0 e−x2 cos(5x) dx

Figure 3.5: Graph of y = e−x2 cos(5x)

Solution

Deﬁne a function:

f(α) = Z ∞

0 e−x2 cos(αx) dx

Diﬀerentiating under the integral sign,

f′(α) = − Z ∞

0 xe−x2 sin(αx) dx

We can now use IBP with u = sin(αx), dv = xe−x2 dx to obtain:

f′(α) = 1 2 h e−x2 sin(αx) i∞ 0 | | {z | } =0−0=0 −α 2 Z ∞

0 e−x2 cos(αx) dx

| | {z | } f(α)

Notice that we can set up a simple diﬀerential equation:

f′(α) = −α 2 f(α)

We can now transition to using Leibniz notation to make solving this a little easier to digest.

df dα = −α 2 f

Multiplying both sides by dα f ,

df f = −α 2 dα

Z df f = − Z α 2 dα

∴ln f = −α2 4 + C Exponentiating both sides,

f(α) = eCe−α2 4

The case when α = 0 is half of the famous Gaussian integral:

1 2 Z ∞

−∞ e−x2 dx = Z ∞

0 e−x2 dx = √π 2

See (9.9) for proof. This integral is core to many disciplines due to its applications in statistics.

=⇒f(α) = √π 2 e−α2 4

To get our desired integral, we evaluate f(5) to get:

f(5) = √π 2 e−52 4

∴ Z ∞

0 e−x2 cos(5x) dx = √π 2 e−25 4

Example 6: Find Z π 4

0 arctan 4 sin(2x) sin(2x) dx

Solution

The substitution u = 2x, du = 2 dx gives

Figure 3.6: Graph of the y = arctan(4 sin(2x)) sin(2x)

I = 1 2 Z π 2

0 arctan(4 sin u) sin u du

Now, deﬁne a function:

f(α) = Z π 2

0 arctan(α sin u) sin u du

Diﬀerentiating under the integral sign,

f′(α) = Z π 2

0 1 1 + α2 sin2 udu

We can multiply by sec2 u sec2 u to get:

f′(α) = Z π 2

0 sec2 u sec2 u + α2 tan2 udu

Using the fact that sec2 u = 1 + tan2 u we can write:

f′(α) = Z π 2

0 sec2 u tan2 u + 1 + α2 tan2 udu

= Z π 2

0 sec2 u α2 + 1 tan2 u + 1du

= 1 α2 + 1 Z π 2

0 sec2 u tan2 u + 1 α2+1 du

The substitution y = tan u, dy = sec2 u du then gives:

f′(α) = 1 α2 + 1 Z ∞

0 dy y2 + 1 α2+1

Which is a standard integral that evaluates to

f′(α) = π 2 √ α2 + 1

Integrating both sides,

Z f′(α) dα = Z π 2 √ α2 + 1 dα

= π 2 sinh−1 α + C

= π 2 ln α + p α2 + 1 + C

Using f(0) = 0 lets us determine the value of C. Hence,

f(α) = π 2 ln α + p α2 + 1

∴I = 1 2f(4) = π 4 ln 4 + √ 17

Example 7: Evaluate Z ∞

0 Z ∞

0 sin x sin y sin(x + y) xy(x + y) dx dy

Figure 3.7: Three-dimensional plot of integrand

Solution Recall that

Figure 3.8: Contour plot of integrand

sin(x + y) = sin x cos y + cos x sin y

Thus,

I = Z ∞

0 Z ∞

0 (sin x cos y + cos x sin y) sin x sin y xy(x + y) dx dy

By symmetry,

I = 2 Z ∞

0 Z ∞

0 sin2 x cos y sin y xy(x + y) dx dy

Using the fact that 2 sin θ cos θ = sin 2θ, we have:

I = Z ∞

0 Z ∞

0 sin2 x sin 2y xy(x + y) dx dy

We can turn the above double integral into a triple integral:

I = Z ∞

0 Z ∞

0 Z ∞

0 sin2 x sin 2y xy e−z(x+y)dz dx dy

Since Z ∞

0 e−ax dx = 1 a We will now introduce an elementary theorem.

Theorem

Let f(x) and g(y) be integrable functions. Then the following equality holds:

Z b

a Z d

c f(x)g(y)dy dx = Z b

a f(x) dx ! Z d

c g(y) dy !

Proof. Note that for any constant k (i.e. independent of x),

Z b

a kf(x) dx = k Z b

a f(x) dx

Also,

Z b

a Z d

c f(x)g(y)dy dx = Z b

a Z d

c f(x)g(y)dy ! dx

Z b

a f(x) Z d

c g(y)dy ! dx

Now, since R d c g(y)dy is a constant, we can write

= Z d

c g(y)dy ! · Z b

a f(x)dx !

Using this theorem, we can split the integral above so that we have a product of integrals:

I = Z ∞

0 Z ∞

0 sin2 x x e−zxdx ! Z ∞

0 sin 2y y e−yzdy dz

Now, deﬁne two functions:

f1(z) = Z ∞

0 sin2 x x e−zxdx

f2(z) = Z ∞

0 sin 2y y e−yzdy

Both these integrals can be easily solved using Feynman’s trick (Diﬀerentiation under the integral sign). Starting with f1 we get:

f′ 1(z) = − Z ∞

0 sin2 x e−zxdx

= −1 2 Z ∞

0 (1 −cos 2x) e−zxdx

= −1 2 Z ∞

0 e−zxdx − Z ∞

0 cos(2x) e−zx dx

The second integral can be easily evaluated using IBP. We therefore have:

f′ 1(z) = z 2z2 + 8 −1 2z

Thus,

f1(z) = Z f′ 1(z) dz = 1 2 Z | z2 + 4 −1 | z z dz

= 1 2 1 2 ln z2 + 4 −ln z + C

It is easy to see that f1(∞) = 0 =⇒C = 0. We then have f1(z) = 1 4 ln 1 + 4 z2

Likewise, we can diﬀerentiate f2 to obtain:

f′ 2(z) = − Z ∞

0 sin(2y)e−yzdy

Evaluating the above integral using IBP,

f′ 2(z) = − 2 z2 + 4

=⇒f2(z) = − Z 2 z2 + 4 dz = −arctan z 2 + C

Using the fact that f2(∞) = 0, we can determine the value of C:

C = lim z→∞arctan z 2

C = π 2 ∴f2(z) = π 2 −arctan z 2

Since arctan 1 x + arctan (x) = π 2

We have that f2(z) = arctan 2 z

Now, back to our original integral:

I = Z ∞

0 Z ∞

0 sin2 x x e−zx dx ! Z ∞

0 sin 2y y e−yz dy dz

= 1 4 Z ∞

0 ln 1 + 4 z2 arctan 2 z dz

We proceed to substitute tan t = 2 z =⇒dz = −2 csc2 t dt

I = Z π 2

0 t csc2(t) ln(sec t) dt

Using IBP with u = t ln(sec t) , dv = csc2(t)dt gives

I = − h t ln(sec t) cot t i π 2 0 + Z π 2

0 cot t | t tan t + ln(sec t) | dt

= Z π 2

0 t dt + Z π 2

0 ln(sec t) cot t dt

= π2 8 + Z π 2

0 ln(sec t) sec2 t −1 tan t dt

Substituting eu = sec t, dt = du tan t we have:

I = π2 8 + Z ∞

0 u e2u −1 du By the substitution 2u →u, the integral is transformed to:

I = π2 8 + 1 4 Z ∞

0 u eu −1du

By deﬁnition (16.2) of the zeta function, we know that:

ζ(s) = 1 Γ(s) Z ∞

0 xs−1 ex −1dx Therefore,

I = π2 8 + 1 4ζ(2)

Plugging in ζ(2) = π2 6 ,

I = π2 8 + π2 24 = π2 6

Example 8: Evaluate Z ∞

0 arctan(3x) arctan(2x) x2 dx

Solution

Deﬁne a function:

Figure 3.9: Graph of y = arctan(3x) arctan(2x) x2

f(α, β) = Z ∞

0 arctan(αx) arctan(βx) x2 dx

Since f is a multi-variable function, we will use partial diﬀerentiation. For the reader who has not taken a course in multivariable calculus, a partial derivative, ∂ ∂x, can be computed by treating all terms not containing x as constants. After diﬀerentiating we get

∂ ∂αf(α, β) = Z ∞

0 arctan(βx) x(1 + α2x2)dx

And,

∂2 ∂α∂β f(α, β) = Z ∞

0 1 (1 + α2x2)(1 + β2x2)dx

= π 2(α + β)

The integral above is a standard one, and can be easily calculated using the method of partial fractions. We can now integrate with respect to β to get:

∂ ∂αf(α, β) = Z ∂2 ∂α∂β f(α, β)dβ

= Z π 2(α + β)dβ

= π 2 ln(α + β) + C(α)

The case ∂ ∂αf(α, β)|β=0= 0 is trivial to calculate. We can then calculate the value of C(α):

C = −π 2 ln α

=⇒ ∂ ∂αf(α, β) = π 2 ln(α + β) −ln α

By symmetry, it is easy to see

∂ ∂β f(α, β) = π 2 ln(α + β) −ln β

We can now integrate with respect to α to obtain an expression for f(α, β).

f(α, β) = Z ∂ ∂αf(α, β) dα = π 2 Z ln(α + β) −ln α dα

= π 2 α ln(α + β) + β ln(α + β) −α ln α + C(β)

Where C(·) denotes the integration constant analogue for multivariable functions. Similarly,

f(α, β) = Z ∂ ∂β f(α, β)dβ = π 2 Z ln(α + β) −ln β dβ

= π 2 α ln(α + β) + β ln(α + β) −β ln β + C(α)

Therefore,

f(α, β) = π 2 α ln(α + β) + β ln(α + β) −β ln β −α ln α

Converting into a single logarithm,

f(α, β) = π 2 ln (α + β)α+β ααββ !

Plugging in our values, we have

Z ∞

0 arctan(3x) arctan(2x) x2 dx = π 2 ln 55 33 · 22 !

3.3 Indirect Approach

Quite a few integrals are actually derivatives of integrals that are easier to compute. One advantage of diﬀerentiation under the inte-

gral sign is that it can go both ways, i.e. one can integrate a derivative of an expression to obtain a result, or one can take the derivative of a known integral to obtain a result. We can start oﬀwith an easy example:

Example 9: Z ∞

0 xα ln x (1 + xα)2 dx

Figure 3.10: Graph of y = xα ln x (1+xα)2 for α = 2

Solution Deﬁne

f(α) = Z ∞

0 dx 1 + xα

Diﬀerentiating under the integral sign gives

f′(α) = − Z ∞

0 xα ln x (1 + xα)2 dx

Notice that our desired integral is −f′(α). We can now use the result from (2.8), f(α) = π α csc π α (3.3)

Therefore,

I = −f′(α) = π csc π α α2 −π2 csc π α cot π α α3

Example 10: Evaluate Z π 2

0 sin x cos x √ tan x ln(tan x) dx

Solution

A straightforward substitution would be u = √ tan x, du = sec2 x 2 √ tan x dx, but our integral needs some rearranging ﬁrst. Notice that we can rearrange our desired integral as:

I = Z π 2

0 4 sec2 x tan2 x ln √ tan x 2 sec4 x √ tan x dx

Therefore the substitution u = √ tan x yields:

I = 4 Z ∞

0 u4 ln u (u4 + 1)2 du

Figure 3.11: Graph of y = sin x cos x √ tan x ln(tan x)

This integral has been already evaluated (See (3.3)). Thus,

I = 4 π 42 csc π 4 ! 1 −π 4 cot π 4 !

= π √ 2(4 −π) 16

3.4 Exercise Problems

1) Find the value of Z 1

0 x2 −1 ln x dx

2) Evaluate Z 1

0 ln(1 + x) 1 + x2 dx

3) Find Z π/2

0 ln α cos2 x + β sin2 x dx for α, β > 0

4) Use diﬀerentiation under the integral sign to evaluate

Z π

−π cos2 x 1 + ax dx

For a > 0.

5) Evaluate Z 2π

0 ecos x cos(sin x) dx

6) Prove that Z ∞

−∞ e−x2dx = √π (Hint: Let f(α) = Z ∞

0 e−α2(1+x2) 1 + x2 dx)

7) Find Z π/2

0 x tan xdx

8) Find Z ∞

0 cos x 1 + x2 dx (Hint: Use the indirect method)

9) Evaluate Z π/2

0 dx α cos2 x + β sin2 x 2 for α, β > 0.

10) Prove Frullani’s theorem

Theorem

Let a, b > 0 and let f be continuously diﬀerentiable on [0, ∞). Suppose that

lim x→∞f(x) Exists and is ﬁnite. Then the following equality holds: Z ∞

0 f(ax) −f(bx) x dx = | f(∞) −f(0) | · ln a b
