# Beta Function

Chapter 11

Beta Function

295

11.1 Deﬁnition

Deﬁnition

The beta function, or the Euler integral of the ﬁrst kind, is most commonly deﬁned as:

B(x, y) = Z 1

0 tx−1(1 −t)y−1dt (11.1)

For R(x), R(y) > 0. A key property of the beta function is

B(x, y) = Γ(x)Γ(y) Γ(x + y) (11.2)

Figure 11.1: Graph of z = B(x, y)

11.2 Special Values

B 1 2, 1 2 = π

B 1 3, 2 3 = 2π √ 3

B 1 4, 3 4 = π √ 2

B (x, 1) = 1 x

11.3 Properties and Representations

We will begin this section by deriving a trigonometric integral for the beta function.

Theorem

The beta function can be given by:

B(x, y) = 2 Z π 2

0 cos2x−1(θ) sin2y−1(θ)dθ, R(x), R(y) > 0

(11.3) Here, R(·) denotes the real part.

Proof. Consider the deﬁnition of the gamma function, (1.7)

Γ(n + 1) = n! = Z ∞

0 tne−tdt

We can then write

Γ(n + 1)Γ(k + 1) = Z ∞

0 tne−tdt Z ∞

0 uke−udu

Substituting t = x2 and u = y2,

Γ(n + 1)Γ(k + 1) = 4 Z ∞

0 x2n+1e−x2dx Z ∞

0 y2k+1e−y2dy

Notice that e−x2 is symmetric around x = 0. Thus,

Γ(n + 1)Γ(k + 1) = Z ∞

−∞ |x|2n+1e−x2dx Z ∞

−∞ |y|2k+1e−y2dy (11.4)

= Z ∞

−∞ Z ∞

−∞ |x|2n+1e−x2|y|2k+1e−y2dx

Transforming into polar coordinates with x = r cos θ, y = r sin θ

Γ(n + 1)Γ(k + 1) = Z 2π

0 Z ∞

0 r · e−r2|r cos θ|2n+1|r sin θ|2k+1drdθ

= Z 2π

0 Z ∞

0 r2n+2k+3e−r2|cos θ|2n+1|sin θ|2k+1drdθ

= Z ∞

0 r2n+2k+3e−r2dr "Z 2π

0 |cos θ|2n+1|sin θ|2k+1dθ #

Notice that the underlined integrand is periodic with a period of π 2 . Thus,

Γ(n + 1)Γ(k + 1)

= 4 Z ∞

0 r2n+2k+3e−r2dr "Z π 2

0 |cos θ|2n+1|sin θ|2k+1dθ #

Since cos θ and sin θ are non-negative for all θ ∈ 0, π 2 , we can get rid of the absolute value sign.

Γ(n+1)Γ(k+1) = 4 Z ∞

0 r2n+2k+3e−r2dr "Z π 2

0 cos2n+1(θ) sin2k+1(θ)dθ #

Substituting u = r2, du = 2rdr gives

Γ(n+1)Γ(k+1) = 2 Z ∞

0 un+k+1e−udu "Z π 2

0 cos2n+1(θ) sin2k+1(θ)dθ #

We will now use the deﬁnition of the gamma function to get

Γ(n + 1)Γ(k + 1) = 2Γ(n + k + 2) Z π 2

0 cos2n+1(θ) sin2k+1(θ)dθ

Γ(n + 1)Γ(k + 1) Γ(n + k + 2) = 2 Z π 2

0 cos2n+1(θ) sin2k+1(θ)dθ

By (11.2), we can express the LHS as:

B(n + 1, k + 1) = 2 Z π 2

0 cos2n+1(θ) sin2k+1(θ)dθ

Or alternatively,

B(x, y) = 2 Z π 2

0 cos2x−1(θ) sin2y−1(θ)dθ

For R(x), R(y) > 0.

A shorter method to derive (11.3) is through the deﬁnition given in (11.1). The substitution t = cos2 u, dt = −2 cos u sin u du into (11.1) gives

B(x, y) = Z 1

0 tx−1(1 −t)y−1dt = −2 Z 0 π 2 cos2x−1(u) sin2y−1(u) du

= 2 Z π 2

0 cos2x−1(u) sin2y−1(u) du

We will now prove an interesting identity.

Theorem

The beta function has a recursive property given by:

B(x, y) = B(x, y + 1) + B(x + 1, y) (11.5)

Proof. Notice that by (11.2) we can write

B(x + 1, y) = Γ(x + 1)Γ(y) Γ(x + y + 1)

= xΓ(x)Γ(y) (x + y)Γ(x + y) = x x + y · Γ(x)Γ(y) Γ(x + y)

We now have the recurrence relation

B(x + 1, y) = x x + y · B (x, y) (11.6)

And, by symmetry,

B(x, y + 1) = y x + y · B(x, y)

Hence,

B(x, y + 1) + B(x + 1, y) = x x + y · B (x, y) + y x + y · B(x, y)

∴B(x, y) = B(x, y + 1) + B(x + 1, y)

Now, for one more!

Theorem

An alternative integral representation of the beta function is given by

B(x, y) = Z ∞

0 ux−1 (1 + u)x+y du | , | R(x), R(y) > 0 | (11.7)

Proof. The substitution t = u+1, dt = | u | 1 (u+1)2 du into (11.1) gives

B(x, y) = Z 1

0 tx−1(1 −t)y−1dt

= Z ∞

0 ux−1 (1 + u)x−1(1 + u)y−1(1 + u)2 du

= Z ∞

0 ux−1 (1 + u)x+y du

For R(x), R(y) > 0.

11.4 Some Problems

Example 1: Find Z ∞

0 ln x 1 + xn dx

Figure 11.2: Graph of y = ln x 1+x2

Solution

Substituting u = xn, du = nxn−1dx gives

I = 1 n2 Z ∞

0 u 1 n−1 ln u 1 + u du

From the deﬁnition of the beta function given in (11.7),

B(x, y) = Z ∞

0 tx−1 (1 + t)x+y dt

Our integral is simply

I = 1 n2 ∂ ∂xB(x, 1 −x) x= 1 n

Since

B(x, y) = Γ(x)Γ(y) Γ(x + y)

We can express I as

I = 1 n2 ∂ ∂x Γ(x)Γ(1 −x) x= 1 n

Recall Euler’s reﬂection formula,

Γ(x)Γ(1 −x) = π csc(πx)

Hence,

I = 1 n2 ∂ ∂x π csc(πx) x= 1 n = −π2 n2 cot π n csc π n

Example 2: Evaluate Z ∞

0 dx √ 1 + x4(1 + xπ)

Solution We will solve a generalized form of the integral here. Deﬁne

f(α) = Z ∞

0 dx √ 1 + x4(1 + xα)

Figure 11.3: Graph of y = 1 √ 1+x4(1+xπ)

We then proceed to apply the u-substitution u = 1 x , dx = −du u2

f(α) = Z ∞

0 dx √ 1 + x4(1 + xα)

= Z 0

∞ 1 q 1 + 1 u4 1 + 1 uα · −du u2

= Z ∞

0 du √ u4 + 1 1 + 1 uα

= Z ∞

0 du √ u4 + 1 · uα 1 + uα

Therefore,

2f(α) = Z ∞

0 du √ u4 + 1 · uα 1 + uα + Z ∞

0 dx √ 1 + x4 · 1 1 + xα

After combining these integrals we obtain

2f(α) = Z ∞

0 dx √ 1 + x4 · xα 1 + xα + 1 1 + xα | | {z | }=1

2f(α) = Z ∞

0 dx √ 1 + x4 Turns out that π was just a distractor! We will now substitute x = √ tan u, dx = sec2 u 2 √ tan udu

2f(α) = 1 2 Z π 2

0 du √ 1 + tan2 u · sec2 u √ tan u

= 1 2 Z π 2

0 du sec u · sec2 u √ tan u

= 1 2 Z π 2

0 sec u √ tan udu

= 1 2 Z π 2

0 cos−1 | 2 (u) sin−1 | 2 (u)du

Using (11.3) gives

8f(α) = Γ 1 4 2

Γ 1 2 = Γ 1 4 2

√π

Therefore,

Z ∞

0 dx √ 1 + x4(1 + xπ) = Γ 1 4 2

8√π (11.8)

Example 3: Find Z π 2

0 cos2 x √ 1 + cos2 x dx

Figure 11.4: Graph of y = cos2 x √ 1+cos2 x

Solution

We ﬁrst substitute u = cos4 x =⇒ du = −4 cos3 x sin x dx. We proceed to solve for dx in terms of u.

dx = −du 4 cos3 x sin x

= −du 4u 3 4 sin x

Note that sin x = √ 1 −cos2 u = p 1 −√u. Therefore,

dx = −du 4u 3 4 p 1 −√u

Thus,

I = Z 0

1 √u p 1 + √u · du 4u 3 4 p 1 −√u

= 1 4 Z 1

0 u−1 4 (1 −u)−1 2 du = 1 4B 3 4, 1 2 We recall that B(x, y) = Γ(x)Γ(y) Γ(x + y) Therefore,

I = Γ 3 4 Γ 1 2

4Γ 5 4

= Γ 3 4 Γ 1 2

Γ 1 4

Upon simplifying we obtain:

∴ Z π 2

0 cos2 x √ 1 + cos2 x dx = Γ 3 4 2 √ 2π (11.9)

Example 4: Evaluate Z ∞

0 dx 1 + xn

Solution

Substituting x = n√ tan2 u, dx = 2 n csc u sec u tan2/n u du gives

I = Z ∞

0 dx 1 + xn = 2 n Z π/2

0 cos1−2/n u sin−1+2/n du

Using (11.3),

I = 1 nB 1 −1 n, 1 n

= 1 nΓ 1 −1 n Γ 1 n

I = π n csc π n Where in the last step we used Euler’s reﬂection formula.

We will now prove the following result.

Theorem

The Legendre duplication formula is given by:

Γ(x)Γ x + 1 2 = 21−2xΓ(2x)√π

Proof. Recall that

sin 2t = 2 sin t cos t =⇒sin2x−1(2t) 22x−1 = cos2x−1(t) sin2x−1(t)

And,

B(x, x) = 2 Z π 2

0 sin2x−1(2t) 22x−1 dt

By (11.3). The substitution u = 2t then gives

B(x, x) = 21−2x Z π

0 sin2x−1(u)du

Since the integrand is symmetric around u = π 2 , we can write

B(x, x) = 2 · 21−2x Z π 2

0 sin2x−1(u)du

= 21−2x · B x, 1 2

= 21−2x · Γ(x)Γ 1 2

Γ x + 1 2

Moreover,

B(x, x) = Γ(x)Γ(x) Γ(2x) Putting it all together,

∴Γ x + 1 2 Γ(x) = 21−2x · Γ(2x)√π (11.10)

Since Γ 1 2 = √π.

11.5 Exercise Problems

1. Prove that B(x, y) = B(y, x) using the integral deﬁnition given in (11.1).

2. Evaluate Z π/2

0 √ sin x dx

3. Find a closed form for Z π/2

0 ln sin x ln tan x dx

4. Use diﬀerentiation under the integral sign and the beta function

to show that Z 1

0 ln x ln(1 −x) dx = 2 −π2 6

5. Prove that the value of an integral of the form Z ∞

0 dx (1 + xa)b (1 + xc)

Is independent of c if ab = 2 (See (11.8)).

6. Evaluate Z ∞

0 4p 1 + x4 −x dx

7.

Challenge Problem

Evaluate Watson’s integral Z π

0 Z π

0 Z π

0 dx dy dz 1 −cos x cos y cos z Hint: Use the substitutions x = 1 2 tan α, y = 1 2 tan β, and z = 1 2 tan γ and then use spherical coordinates.
