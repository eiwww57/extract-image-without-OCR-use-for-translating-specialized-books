# Basic Integration

Chapter 2

Basic Integration

59

In this chapter, we will explore and review basic integration techniques such as u-substitution, integration by parts, partial fraction decomposition, etc. We will try to apply these methods creatively to a collection of elementary yet unique problems. With that in mind, let’s get started!

Figure 2.1: The notation for the indeﬁnite integral, Z , was introduced by Leibniz in 1675. He adapted it from an archaic form of the letter s, standing for summa (Latin for "sum" or "total").

2.1 Riemann Integral

Deﬁnition

For a function f(x) that is continuous on the interval [a, b], we can divide the interval into n subintervals, each with length ∆x, and from each interval choose a point xk. The deﬁnite integral is then

Z b

a f(x) dx = lim n→∞ n X

k=1 f(xk)∆x

This deﬁnition, provided by the German mathematician Bernhard Riemann, expresses area as a combination of inﬁnitely many verticallyoriented rectangles, a technique known as Riemann sums. As the rectangles get thinner (∆x →0), the total area of the rectangles

approaches the value of the integral.

Perhaps the most advantageous aspect of the Riemann deﬁnition is its easy visualization! Consider the graph of y = x2 in ﬁgure 2.2. We will begin by estimating the integral, or area under the curve.

Figure 2.2: Graph of y = x2 on x ∈[0, 1]

Since it is a nonstandard shape, we will approximate it using standard shapes, namely rectangles. We will start our approximation with two subintervals, or two rectangles.

Figure 2.3: Graph of the midpoint Riemann sums for y = x2 on [0, 1] with only two subintervals

Note that this is a midpoint Riemann sum. Our thought experiment here will work for any Riemann sum, since as the rectangles get thinner and thinner, the diﬀerence between f(xk) of diﬀerent Riemann sums will approach 0.

Now, back to our thought experiment. We can see that there are areas that our rectangles do not cover and some areas that our rectangles add. To minimize these errors, we have to add more rectangles! Let us now increase the number of subintervals from 2 to 10.

As one can see in ﬁgure 2.4, we now have a much better estimate of integral, or the area under the curve. As we let the number of subintervals approach ∞(and consequently their width approach 0), this approximation will become an exact value for area!

Figure 2.4: Graph of the midpoint Riemann sums for y = x2 on [0, 1] with ten subintervals

However, the Riemann integral has its limitations, which are often worked around by invoking the Lebesgue deﬁnition of integration.

2.2 Lebesgue Integral

The Lebesgue integral is another deﬁnition of the integral proposed in 1904 by the French mathematician Henri Lebesgue. The formal deﬁnition of the Lebesgue integral involves measure theory, which is beyond the scope of the book. A helpful intuitive picture of the Lebesgue integral can be given by thinking of the Lebesgue integral as taking the areas of horizontal rectangles instead of the vertical rectangles one encounters in the Riemann deﬁnition.

In describing his method, Lebesgue said:1

I have to pay a certain sum, which I have collected in my pocket. I take the bills and coins out of my pocket and give them to the creditor in the order I ﬁnd them until I have reached the total sum. This is the Riemann integral. But I can proceed diﬀerently. After I have taken all the money out of my pocket I order the bills and coins according to identical values and then I pay the several heaps one after the other to the creditor. This is my integral.

In essence, the Lebesgue integral approximates the total area by dividing it into horizontal strips instead of the vertical strips in the Riemann deﬁnition. The Lebesgue integral asks "for each y-value, how many x-values produce this value?"

The Lebesgue integral more or less became the "oﬃcial" integral of research mathematics. However, rarely do engineers and scientists employ this deﬁnition. In most scenarios, the Riemann deﬁnition suﬃces. A funny quote is given by the American electrical engineer and computer scientist Richard Hamming who declared conﬁdently

...for more than 40 years I have claimed that if whether an airplane would ﬂy or not depended on whether some function that arose in its design was Lebesgue but not Riemann integrable, then I would not ﬂy in it. Would you? Does Nature recognize the diﬀerence? I doubt it!

See footnote for the full article2.

1Gowers, T., Barrow-Green, J., Leader, I. (2008). The Princeton companion to mathematics. Princeton, NJ: Princeton University Press. 2Hamming, R. W. (1998). Mathematics on a Distant Planet. The American Mathematical Monthly, 105(7), 640. doi: 10.2307/2589247

2.3 The u-substitution

We start by introducing an extremely useful identity.

Proposition. Let f(x) be an integrable function. We then have

Z b

a f (x) dx = Z b

a f (a + b −x) dx (2.1)

Proof. Let

I = Z b

a f (x) dx

Also, let x = a + b −t, dx = −dt. This then transforms I into:

I = Z a

b f (a + b −t) (−dt)

= Z b

a f (a + b −t) dt

Rewriting using x,

I = Z b

a f (a + b −x) dx

This formula is akin to "integrating backwards." It will be used extensively throughout this book, and is especially useful for trigonometric integrals. To start the chapter oﬀ, we will begin with an elegant result involving (2.1).

Example 1: Evaluate Z π

0 x sin x 1 + cos2 xdx

Figure 2.5: Graph of y = x sin x 1+cos2 x

Solution

Using (2.1) gives:

I = Z π

0 (π −x) sin (π −x) 1 + cos2 (π −x) dx

Adding our original integral with the transformed integral above,

2I = Z π

0 x sin x 1 + cos2 x + (π −x) sin (π −x) 1 + cos2 (π −x) dx

I = 1 2 Z π

0 x sin x 1 + cos2 x + (π −x) sin (π −x) 1 + cos2 (π −x) dx

We can simplify by using the identities sin (π −x) = sin x,

cos2 (π −x) = cos2 x:

I = 1 2 Z π

0 π sin x 1 + cos2 x dx

We now proceed to make the u-substitution u = cos x, du = −sin x dx

π 2 Z −1

1 −du 1 + u2 = π 2 arctan u 1

−1 = π2 4

Evaluating our integral with Mathematica,

In[7]:= Z π 0 x Sin[x] 1+Cos[x]2 dx

Out[7]= π2 4

Example 2: Evaluate Z π 2

0 ln (sin x)dx

Solution We will use a unique approach to this problem utilizing our reﬂection identity, (2.1).

I = Z π 2

0 ln sin π 2 −x ! dx = Z π 2

0 ln (cos x) dx

Adding our original and transformed integral,

2I = Z π 2

0 ln (sin x) dx + Z π 2

0 ln (cos x) dx

Figure 2.6: Graph of y = ln (sin x)

= Z π 2

0 ln (cos x sin x) dx

Using 2 sin x cos x = sin (2x), we have:

2I = Z π 2

0 ln 2 cos x sin x 2 dx = Z π 2

0 ln (sin 2x) −ln 2 dx

= Z π 2

0 ln (sin 2x) dx −π ln 2 2 We proceed to make the u-substitution u = 2x , dx = du 2 which transforms the above expression to:

2I = 1 2 Z π

0 ln (sin u) du −π ln 2 2

The period of sin 2x is 2π 2 = π from which we can deduce that:

1 2 Z π

0 ln (sin u) du = Z π 2

0 ln (sin u) du

Therefore,

2I = Z π 2

0 ln (sin u) du

| | {z | } I −π ln 2 2

=⇒2I = I −π ln 2 2 Z π 2

0 ln(sin x) dx = −π ln 2 2 (2.2)

Mathrmatica gives the same answer,

In[8]:= Z π 2 0 Log[Sin[x]]dx

Out[8]= -1 2 π Log[2]

Example 3: Evaluate Z π

0 x sin x cos2 x + 1 2 dx

Solution Using (2.1),

I = Z π

0 (π −x) sin (π −x) cos2(π −x) + 1 2 dx

= Z π

0 π sin (x) cos2(x) + 1 2 dx − Z π

0 x sin (x) cos2(x) + 1 2 dx | | {z | } I =⇒I = π 2 Z π

0 sin (x) cos2(x) + 1 2 dx

Figure 2.7: Graph of y = x sin x (cos2 x+1) 2

We apply the intuitive u-substitution u = cos x , du = −sin x dx. In doing so we get: I = π 2 Z 1

−1 du u2 + 1 2

Substituting again with u = tan x, du = sec2(x) dx gives

I = π 2 Z π 4

−π 4 sec2 x (sec2 x)2 dx

= π 2 Z π 4

−π 4 cos2 x dx

Using cos2 x = 1 + cos 2x 2 Then gives: I = π 4 Z π 4

−π 4 dx + Z π 4

−π 4 cos(2x) dx !

Which can be easily evaluated to

I = π 4 π 2 + 1

I = π2 8 + π 4 Let’s see what Mathematica gives,

In[9]:= Z π 0 xSin[x] (1+Cos[x]2)2 dx

Out[9]= 1 8 π (2+π)

Which, if expanded, equals π2 8 + π 4 .

Example 4: Evaluate Z 1

0 ln | Γ(x) | dx

Solution

It is worth noting that this result is due to the well-known Swiss polymath Leonhard Euler. We start our solution by using (2.1),

I = Z 1

0 ln | Γ(x) | dx = Z 1

0 ln | Γ(1 −x) | dx

We will now introduce Euler’s reﬂection formula:

Figure 2.8: Graph of the y = ln Γ(x)

Theorem

The well-known Euler’s reﬂection formula is given by:

Γ(x)Γ(1 −x) = π csc πx (2.3)

Where x /∈Z. See (9.3) for proof.

Taking the natural logarithm of both sides in (2.3) gives

ln Γ(x) + ln Γ(1 −x) = ln π + ln csc (πx) = ln π −ln sin (πx)

Therefore,

2I = Z 1

0 ln | Γ(x) | + ln | Γ(1 −x) | dx = Z 1

0 ln π −ln sin (πx) dx

2I = Z 1

0 ln π dx − Z 1

0 ln sin (πx) dx

We proceed to substitute u = πx, du = πdx to get:

2I = ln π −1 π Z π

0 ln sin (u)du

It is easy to see that ln (sin u) is symmetric around u = π 2 . Using this symmetry, we can write

Z π

0 ln sin (u) du = 2 Z π 2

0 ln sin (u) du

We have already evaluated the latter integral in (2.2). Hence,

2I = ln π −2 π · −π ln 2 2

= ln π + ln 2

Finally we obtain Z 1

0 ln Γ(x) dx = ln 2π 2 (2.4)

Evaluating with Mathematica,

In[10]:= Z 1 0 Log[Gamma[x]]dx

Out[10]= 1 2 Log[2 π]

Example 5: Deﬁne I1 = Z ∞

0 1 1 + x13 dx and I2 = Z ∞

0 1 13 + x13 dx . Find I2 I1 .

Solution

Figure 2.9: Graph of the integrands in I1 and I2

Since Z ∞

0 e−axdx = 1 a

We can write I1 as a double integral.

I1 = Z ∞

0 1 1 + x13 dx = Z ∞

0 Z ∞

0 e−y(1+x13)dy dx

Let t = yx13, dt = 13x12y dx, which then transforms I1 into: I1 = 1 13 Z ∞

0 e−tt−12 13 dt · Z ∞

0 e−yy−1 13 dy (2.5)

We now will use the same substitution on I2. In doing so we obtain:

I2 = Z ∞

0 Z ∞

0 e−y(13+x13)dy dx

= 1 13 Z ∞

0 e−tt−12 13 dt Z ∞

0 e−13yy−1 13 dy

Notice that the only diﬀerence is the coeﬃcient of y in the exponential. To get our desired ratio without directly evaluating these integrals, we will change the coeﬃcient of y in I2 through the usubstitution u = 13y, du = 13dy.

I2 = 1 13 · 13 Z ∞

0 e−tt−12 13 dt Z ∞

0 e−u u 13 −1 13 du

= 13 1 13 13 1 13 Z ∞

0 e−tt−12 13 dt Z ∞

0 e−uu−1 13 du

The expression in parentheses is identical to (2.5). Thus,

I2 = 13−12 13 I1 =⇒I2 I1 = 13−12 13

We can see if Mathematica can generate an exact value,

In[11]:= Z ∞ 0 1 13+x13 dx Z ∞

0 1 1+x13 dx

Out[11]= 1 1312/13

Example 6: Evaluate Z 1

0 ln cos πx 2 x2 + x dx

Solution We will split the integrand using partial fractions since

Figure 2.10: Graph of y = ln | cos( πx | 2 ) x2+x

x2 + x = (x)(x + 1)

∴I = Z 1

0 ln cos πx 2 x dx − Z 1

0 ln cos πx 2 x + 1 dx

Using the trigonometric identity 2 sin x cos x = sin 2x we can derive that cos πx 2 = sin (πx) 2 sin( πx 2 ). Thus,

I = Z 1

0 ln sin (πx) 2 sin( πx 2 ) x dx − Z 1

0 ln cos πx 2 x + 1 dx

By the reﬂection property of integration,

I = Z 1

0 ln sin (πx) 2 x dx − Z 1

0 ln sin πx 2 x dx − Z 1

0 ln cos πx 2 x + 1 dx

= Z 1

0 ln sin (πx) 2 x dx

| | {z | } (1) − Z 1

0 ln sin π(1−x) 2

1 −x dx

| | {z | } (2) − Z 1

0 ln cos πx 2 x + 1 dx

| | {z | } (3)

We will proceed to substitute u = −x , du = −dx in (2)

I = Z 1

0 ln sin (πx) 2 x dx

| | {z | } (1) − Z 0

−1 ln cos πu 2 u + 1 du

| | {z | } (2) − Z 1

0 ln cos πx 2 x + 1 dx

| | {z | } (3) | | {z | } Same integrand

Combining (2) and (3) we obtain

I = Z 1

0 ln sin (πx) 2 x dx

| | {z | } (1) − Z 1

−1 ln cos πx 2 x + 1 dx

| | {z | } (2*)

Now, we substitute u = 1 + x , du = dx into (2*)

I = Z 1

0 ln sin (πx) 2 x dx − Z 2

0 ln sin πu 2 u du

Now, since our integrands are not deﬁned at 0, we need to take the limit as the lower bound approaches 0. Notice that if we were attempting to evaluate the indeﬁnite integral, this step would not be needed at this time. However, it is not possible to derive the above indeﬁnite integrals (anti-derivatives) in standard mathematical functions, so we have to go with the deﬁnite integral route.

I = lim h→0 

 Z 1

h ln sin (πx) 2 x dx − Z 2

h ln sin πx 2 x dx 



= lim h→0 

 Z 1

h ln sin (πx) x dx

| | {z | } (1) − Z 2

h ln sin πx 2 x dx

| | {z | } (2*) − Z 1

h ln 2 x dx 



Substituting again into (2*) with u = x 2 , du = dx 2

I = lim h→0 

 Z 1

h ln sin (πx) x dx

| | {z | } (1) − Z 1 h 2 ln sin (πu) u du

| | {z | } (2*) + ln 2 ln h 



Combining (1) and (2*) we obtain:

I = lim h→0 " − Z h h 2 ln sin (πx) x dx + ln 2 ln h #

As x →0 , sin x ≈x. Since h →0, we can use this in the above integral to get

I = lim h→0 " − Z h h 2 ln (πx) x dx + ln 2 ln h #

= lim h→0 " − Z h h 2 ln (x) x dx − Z h h 2 ln π x dx + ln 2 ln h #

Our ﬁrst integral above can be calculated using

Z ln x x dx = (ln x)2 2 Therefore,

I = lim h→0  −1 2 " (ln h)2 − ln h 2 2# − " ln π ln h −ln h 2 # + ln 2 ln h 



= lim h→0 " −1 2 ln h + ln h 2 ln h −ln h 2 + ln 2 ln h −ln π ln 2 #

Where in the last line we used the identity a2 −b2 = (a + b)(a −b). Continuing with our solution,

I = lim h→0  −1 2 ln h2 2 ! (ln 2) + ln 2 ln h −ln π ln 2 



= lim h→0 −1 2 (2 ln h −ln 2) (ln 2) + ln 2 ln h −ln π ln 2 The terms containing h will cancel out so we are only left with:

I = ln2 2 2 −ln 2 ln π

Oh well, that was a lot of work! To be conﬁdent in our result, we can check with Mathematica. Unfortunately, Mathematica only provides a numerical answer. However, we can check the diﬀerence between our value above and Mathematica’s numerical approximation,

In[12]:= N[ Z 1 0 Log[Cos[ π x 2 ]] x2+x dx] -(Log[2]2 2 -Log[ π] Log[2])

Out[12]= -8.881784197001252*10^-16

Here, N[·] denotes Mathematica’s numerical value function.

Example 7: Evaluate Z 1

0 x ln x √ 1 −x2 dx

Figure 2.11: Graph of y = x ln x √ 1−x2

Solution Let u = √ 1 −x2, du = − | √ | x 1−x2 dx. Our integral is then

I = − Z 0

1 ln p 1 −u2 du

= 1 2 Z 1

0 ln 1 −u2 du

We can split I into two integrals using basic logarithm rules,

I = 1 2 Z 1

0 ln (1 + u) + ln (1 −u) du

= 1 2 "Z 1

0 ln (1 + u) du + Z 1

0 ln (1 −u) du #

= 1 2 h u ln u −u i2 1 − h u ln u −u i0 1

Since limu→0 u ln u = 0,

∴ Z 1

0 x ln x √ 1 −x2 dx = 2 ln 2 −2 2 = ln 2 −1 (2.6)

Checking with Mathematica,

In[13]:= Z 1 0 xLog[x] q 1-x2 dx

Out[13]= -1+Log[2]

We saw how u-substitutions can make seemingly hard integrals simple. In the next section, we will see some other elementary ways to solve integrals.

2.4 Other Problems

Theorem

Integration by parts, also known as IBP, is one of the most common integration techniques. It is derived from the product rule,

(uv)′ = u′v + v′u

And is its analogue in integration. The rule states that

Z u dv = uv − Z v du (2.7)

For two continuous and diﬀerentiable functions u and v.

For deﬁnite integrals, we have

Z b

a u dv = [uv]b a − Z b

a v du

This result can be extended to three functions, u, v, w:

Z b

a uv dw = h uvw ib a − Z b

a uw dv − Z b

a vw du

This technique was ﬁrst discovered by the English mathematician Brook Taylor, who also discovered Taylor series3.

Proof. Consider the statement of the product rule:

(uv)′ = u′v + v′u

3TAYLOR, B. (1715). Methodus Incrementorum directa et inversa. Londini: Apud Gul. Innys.

Deﬁne u = u(x) and v = v(x), i.e. u, v are functions of x. Integrating both sides with respect to x,

Z | (uv)′ = | Z u′v + v′u

uv = Z u′v + Z v′u

Rearranging this formula gives:

Z v′u = uv − Z u′v

Expressing this in Leibniz notation,

Z u dv = uv − Z v du

This can be easily applied to deﬁnite integrals

Z b

a u dv = [uv]b a − Z b

a v du

By the ﬁrst fundamental theorem of calculus.

Now, let’s apply our skills!

Example 8: Find Z ∞

0 arcsin e−x dx

Solution

Sometimes it is more convenient to do a substitution in terms of functions on both sides. In essence, the substitution form is:

Figure 2.12: Graph of y = arcsin e−x

f(u) = g(x)

Instead of u = f−1 g(x) . Also, the introduction of another variable, namely u, is not necessary. One can do a direct substitution in the same variable. In this case, we would like to substitute e−x →sin x. For the sake of ease, we can also write this as e−x = sin u, e−xdx = −cos u du =⇒dx = −cot u du and obtain that we need to substitute dx →−cot x dx. As one gains more practice with such procedures, it will become almost second nature!

I = Z π 2

0 x cot x dx

Using integration by parts with u = x, du = dx and dv = cot x dx, v = ln sin x leads us to

I = [x ln sin x] π 2 0 − Z π 2

0 ln sin x dx

I = π 2 ln 2 See (2.2) for the evaluation of the integral. We can check Mathematica to verify our solution,

In[14]:= Z ∞ 0 ArcSin[e-x]dx

Out[14]= 1 2 π Log[2]

Example 9: Find Z sin(2019x) sin2017 x dx

Solution We will show that for any n,

In = Z sin(nx) sinn−2 x dx = sinn−1 x sin (n −1)x n −1 + C

We will start by splitting up n into n −1 and 1

In = Z sin (n −1)x + x sinn−2 x dx

By using the fact that

sin(α + β) = sin α cos β + sin β cos α

We obtain:

In = Z sin (n −1)x cos(x) sinn−2 x+sin x cos (n −1)x sinn−2 x dx

= Z sin (n −1)x cos(x) sinn−2 x + cos (n −1)x sinn−1 x dx

We proceed to multiply by n−1 n−1 to get

In = 1 n −1 Z sin (n −1)x (n −1) cos(x) sinn−2 x

+ (n −1) cos (n −1)x sinn−1 x dx

Notice that

sinn−1 x | ′ | = (n −1) cos(x) sinn−2 x

And sin (n −1)x ′ = (n −1) cos (n −1)x

Therefore,

In = 1 n −1 Z sin (n −1)x (sinn−1 x)′+ sin (n −1)x ′ sinn−1 x dx

The integrand is simply sinn−1 x sin (n −1)x ′ by the product rule. Therefore,

In = 1 n −1 Z sin (n −1)x sinn−1 x ′ dx

= sin (n −1)x sinn−1 x n −1 + C

We can now plug in our desired value, n = 2019

Figure 2.13: Graph of the y = n√ sinn x + cosn x for n = 1000

I2019 = sin(2018x) sin2018 x 2018 + C

Mathematica gives

In[15]:= Z Sin[2019 x] Sin[x]2017dx

Out[15]= Sin[x]2018 Sin[2018 x] 2018

Example 10: Find lim n→∞ Z π 2

0 n√ sinn x + cosn x dx

Solution Let

A = lim n→∞ n√ sinn x + cosn x = lim n→∞ cos x n√ 1 + tann x

Where we factored out cosn x in the last step. Also, let

B = lim n→∞ n√ 1 + tann x

=⇒ln B = lim n→∞ ln (1 + tann x) n

Notice that when x ∈ 0, π 4 , tan x ∈[0, 1). Hence, when x ∈ 0, π 4 , we know that ln B = 0 and B = 1 since as n →∞, tann x = 0. On the other hand, when x ∈ π 4 , π 2 , tan x ∈[1, ∞). We can then deduce that B = n√ tann x = tan x. Our integrand is then simply

B cos x = ( cos x | , x ∈ | 0, π 4 cos x tan x = sin x | , x ∈ | π | 4 , π 2

Even though tan x diverges at x = π 2 , we can see that

lim x→π 2 A = lim x→π 2 B cos x = 1

Therefore,

lim n→∞ Z π 2

0 n√ sinn x + cosn x dx

= Z π 4

0 cos x dx + Z π 2

π 4 sin x dx

= [ sin x] π 4 0 −[ cos x] π 2π 4

= √ 2

For n = 1000, Mathematica gives ≈1.414.

Example 11: Find an expression for Z ∞

0 1 1 + xn dx for n > 1.

Figure 2.14: Graph of y = 1 1+xn for n = 2, 3, · · · , 7

Solution We will express this integral as a double integral similar to what we did in (2.5). In doing so we obtain:

I = Z ∞

0 Z ∞

0 e−y(1+xn)dx dy

Then we substitute u = yxn , du = nxn−1y dx . Therefore, our double integral expressed as a product of two integrals is

I = Z ∞

0 Z ∞

0 e−ye−yxndx dy = 1 n Z ∞

0 e−yy−1 n dy Z ∞

0 u 1 n−1e−udu

Notice that the ﬁrst integral is simply Γ 1 −1 n and the second

integral is Γ 1 n . Here, Γ denotes the Gamma function as usual (See (1.7)). Using Euler’s reﬂection formula, (2.3), we can write this as Z ∞

0 1 1 + xn dx = π n csc π n (2.8)

Checking with Mathematica,

In[16]:= Z ∞ 0 1 1+xn dx

Out[16]= ConditionalExpression[ π Csc[π n ] n ,Re[n]>1]

Example 12: Evaluate the integral Z ∞

0 ln x2 x2 + a2 dx where a is a constant.

Solution We begin by substituting x = a2 u , dx = −a2 u2 du

I(a) = 2 Z ∞

0 a2 (2 ln a −ln u) u2 | u2 + a2 | a4 du

= 2 Z ∞

0 2 ln a −ln u a2 + u2 du

= 4 ln a Z ∞

0 du a2 + u2 −2 Z ∞

0 ln u a2 + u2 du | | {z | } I(a)

Therefore,

2I(a) = 4 ln a Z ∞

0 du a2 + u2 The substitution u = a tan y , du = a sec2 y dy gives:

I(a) = 2 ln a Z π 2

0 a sec2 y a2 tan2 y + 1 dy = 2 ln a a Z π 2

0 dy

=⇒I(a) = π ln a a Here, Mathematica returns the same result.

In[17]:= Z ∞ 0 Log[x2] x2+a2 dx

Example 13: Find Z √ 6

1 q 4x2+1 x2−1 x dx

Solution Let u = q 4x2+1 x2−1 . Therefore,

u2 = 4x2 + 1 x2 −1 = 4(x2 −1) + 5 x2 −1 =⇒u2 −4 = 5 x2 −1

We now need to obtain an expression for dx in terms of u only. With some algebraic manipulation we obtain:

1 u2 −4 = x2 −1 5

Figure 2.15: Graph of y = r 4x2+1 x2−1 x

5 u2 −4 + u2 −4 u2 −4 = x2 x2 = u2 + 1 u2 −4 (2.9)

Diﬀerentiating both sides,

2x dx = −10u (u2 −4)2 du (2.10)

Now we proceed to ﬁnd dx x . We start by writing

dx x = 2x 2x2 dx

Plugging in our results from (2.9) and (2.10),

dx x = −10u (u2 −4)2 du · u2 −4 2(u2 + 1)

= −5u (u2 −4)(u2 + 1)du Therefore,

I = Z ∞ √ 5 5u2 (u2 −4)(u2 + 1)du

Using the method of partial fractions we obtain:

I = Z ∞ √ 5 4 u2 −4 + 1 u2 + 1du

= Z ∞ √ 5 1 u −2 − 1 u + 2 du + h arctan u i∞ √ 5

= " ln u −2 u + 2 #∞ √ 5 + π 2 −arctan √ 5

= −ln √ 5 −2 √ 5 + 2 ! + π 2 −arctan √ 5

Simplifying, I = 2 ln 2 + √ 5 + π 2 −arctan √ 5

Let’s see what Mathematica gives,

In[18]:= Z √ 6

1 s 4x2+1 x2-1 x dx

Out[18]= 2 ArcSinh[2]+ArcTan[ 1 √ 5 ]

Which are equivalent since

sinh−1 x = ln | p | x2 + 1 + x

And

arctan x = π 2 −arctan x−1

Example 14: Evaluate Z 1

0 arcsin 2x 1+x2 1 + x2 dx

Figure 2.16: Graph of y = arcsin 2x 1+x2 1+x2

Solution

In general, a 1 + x2 term in the denominator is a tell-tale sign that the substitution x = tan u will work, so we begin by letting x = tan u , dx = sec2 u du. Our integral is then transformed to

I = Z π 4

0 arcsin 2 tan u 1+tan2 u 1 + tan2 u · sec2 u du

I = Z π 4

0 arcsin 2 tan u 1 + tan2 u du

We proceed to apply the trigonometric identity:

sin u = 2 tan u 2 1 + tan2 u 2 =⇒sin 2u = 2 tan u 1 + tan2 u

Which gives

I = Z π 4

0 arcsin (sin 2u) du

On the interval [0, π 4 ], arcsin (sin 2u) = 2u. Therefore,

I = Z π 4

0 2u du

I = π2 16 (2.11)

Mathematica also gives this value as well

In[19]:= Z 1 0 ArcSin[ 2 x 1+x2 ] 1+x2 dx

Out[19]= π2 16

We can end this chapter with an interesting formula

Theorem

Let f(x) be an even Riemann-integrable function on [−α, α] and g(x) an odd Riemann-integrable function on [−α, α], where α ∈R. We then have: Z α

−α f(x) 1 + bg(x) dx = Z α

0 f(x)dx (2.12)

For any b ∈R+.

Proof. Notice that we can write (2.12) as:

Z α

−α f(x) 1 + bg(x) dx = Z 0

−α f(x) 1 + bg(x) | | {z | } I1 dx + Z α

0 f(x) 1 + bg(x) dx | | {z | } I2

The substitution u = −x, du = −dx in I1 gives:

I1 = Z α

0 f(−u) 1 + bg(−u) du

Using the fact that f(u) is even and g(u) is odd, we have

I1 = Z α

0 f(u) 1 + b−g(u) du

Multiplying by bg(u) bg(u) ,

I1 = Z α

0 f(u)bg(u) 1 + bg(u) du

Hence,

Z α

−α f(x) 1 + bg(x) dx = I1 + I2

= Z α

0 f(u)bg(u) 1 + bg(u) du + Z α

0 f(x) 1 + bg(x) dx

= Z α

0 1 + bg(u) f(u)

1 + bg(u) du

= Z α

0 f(u) du

= Z α

0 f(x) dx

Example 15: Evaluate Z π

−π sin2 x 1 + ex3 dx

Solution

Notice that we can use (2.12) since f(x) = sin2 x is an even function on [−π, π] and g(x) = x3 is an odd function on [−π, π]. We then have:

I = Z π

−π sin2 x 1 + ex3 dx

= Z π

0 sin2 xdx

= 1 2 h x −sin x cos x iπ 0

= π 2

Figure 2.17: Graph of y = sin2 x 1+ex3

Verifying with Mathematica,

In[20]:= Z π -π Sin[x]2 1+ex3 dx

Out[20]= π 2

And here we see the beauty of generalization!

In the ﬁrst two chapters we saw how our elementary calculus tools can solve a plethora of problems through creative application of these tools. In nonstandard mathematical problems such as the ones presented in this book, expanding one’s mathematical toolkit

is of tremendous help. However, the mastery of one’s toolkit will lead to far more ingenious and creative solutions! In the proceeding chapters, we will explore and master additional tools to add to your toolkit.

2.5 Exercise Problems

1) Evaluate Z ∞

0 dx (1 + x)3 + 1 (Hint: u3 + 1 = (u2 −u + 1)(u + 1))

2) Evaluate Z 1

0 ln(1 + x) 1 + x2 dx

3) Find Z π 2

0 √ tan x sin x(sin x + cos x)dx

4) Find Z √ 3

1 dx 1 + x23/2

5) Evaluate Z π

0 √ 1 −sin x dx

6) Evaluate Z π/2

0 dx 1 + tan2019 x (Hint: 2019 is a distractor)

7) Find Z ∞

0 ln x x2 + 2x + 4dx (Hint: Let u = 4 x)

8) Find Z 2π

0 3 −cos x 3 + cos xdx (Hint: Use the substitution u = tan x 2. See (2.11))

9) Show that 22 7 > π using the integral Z 1

0 x4(1 −x)4 1 + x2 dx (Source:

1968 Putnam competition)

10) Deﬁne I(a) = Z π 4

0 ex tana x dx. Find lim a→∞aI(a)
