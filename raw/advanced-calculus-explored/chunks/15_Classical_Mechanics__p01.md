# Classical Mechanics

Chapter 14

Classical Mechanics

345

14.1 Introduction

We begin this chapter by deﬁning the Lagrangian.

Deﬁnition

The Lagrangian is the central feature of Lagrangian mechanics. Lagrangian mechanics uses a quantity named the Lagrangian to summarize the dynamics of the entire system. The non relativistic Lagrangian is deﬁned as:

L = KE −U

Where U and KE represent potential energy and kinetic energy, respectively.

Deﬁnition

Lagrangian mechanics was introduced by the Italian-French mathematician and astronomer Joseph-Louis Lagrange in 1788. It introduced a more systematic and sophisticated way of analyzing classical systems compared to Newtonian mechanics. No new physics is introduced in Lagrangian mechanics, however, the focus is shifted from analyzing forces to energies.

14.1.1 The Lagrange Equations

When using the Lagrangian, either the Lagrange equations of the ﬁrst kind or the Lagrange equations of the second kind are used to analyze a particular system.

The Lagrange equations for any general coordinate qi are:1

1Hand, L. N.; Finch, J. D. Analytical Mechanics (2nd ed.). Cambridge University Press. p. 23. ISBN 9780521575720.

- First kind ∂L ∂rn −d dt ∂L ∂˙rn + N X n=1 λk ∂fi ∂rn = 0 (14.1)

- Second kind d dt ∂L ∂˙qn = ∂L ∂qn (14.2)

Where the subscript n denotes the nth particle, N denotes the number of constraints and λk denotes the Lagrange multiplier for the kth constraint equation. Also,

∂ ∂rk ≡ ∂ ∂xk , ∂ ∂yk , ∂ ∂zk , ∂ ∂˙rk ≡ ∂ ∂˙xk , ∂ ∂˙yk , ∂ ∂˙zk

Where r = (x, y, z) denotes a particle’s position in space and an overhead dot denotes a time derivative.

14.2 The Falling Chain

Find the time it takes for a heavy chain of mass M and length L to fall into complete extension if initially the chain is at rest and point B is held right next to A and then released. There are no internal friction forces so mechanical energy is conserved. Assume the chain is inextensible and perfectly ﬂexible.

Solution

Deﬁne our 1-dimensional axis as beginning from the ceiling, with the + direction pointing down. Hence, our initial potential energy is equal to 0.

When point B is x away from the ceiling, or at point x, the LHS of the chain is L+x 2 in length. Given that the density of the chain is M L , we can write the LHS’s mass as

A B

Figure 14.1: Visualization of the falling chain. Figure generated using TikZ software

MLHS = L + x 2L M

Also, the LHS has a center of mass located at

CMLHS = L + x 4

For the RHS, notice that it has length L−x 2 when B is at x, and has a mass MRHS = L −x 2L M The LHS of the chain begins at x, so its center of mass is at

CMRHS = x + L −x 4 = L + 3x 4

The total gravitational potential energy of our chain system is simply the sum of the potential energies of both sides. Equivalently,

U = ULHS + URHS

Where ULHS = −g · MLHS · CMLHS URHS = −g · MRHS · CMRHS Here, g denotes the local acceleration due to gravity. We can then write

U = −Mg 4L L2 + 2Lx −x2

Notice that the LHS is stationary, but the RHS is in motion. The kinetic energy is then:

KELHS + KELHS = 0 + ˙x2 2 MRHS = M(L −x) ˙x2 4L

Where ˙x is simply the instantaneous velocity of the RHS when point B is at point x. Notice that the overall energy of the system must be constant by the principle of the conversation of energy, i.e.

Ex = Einitial

Ux + KEx = Uinitial + :0 KEinitial

The initial energy of the system had no kinetic component, as we are considering the system before free fall. The center of mass of the initial system is at L 4 . Hence,

M(L −x) ˙x2 4L −Mg 4L L2 + 2Lx −x2 = −MLg 4 We want to isolate ˙x so that we can ﬁgure out the time it takes for B to reach x = L. With some algebraic manipulations we get

(L −x) ˙x2 −g | L2 + 2Lx −x2 | = −gL2

(L −x) ˙x2 = gL2 + 2gLx −gx2 −gL2

(L −x) ˙x2 = 2Lgx −gx2 = gx(2L −x)

˙x = r gx(2L −x) L −x

We can solve for dt, the inﬁnitesmal change in time, as:

dt dx = s L −x gx(2L −x)

dt = s L −x gx(2L −x)dx

Therefore, the time it takes for point B to reach x = L from x = 0 is simply the sum of the inﬁnitesimal dt’s as dt →0. We have to sum those inﬁnitesimal time intervals from x = 0, our initial condition, to x = L, the fully extended position. From chapter two, we know this notion as the deﬁnite integral. Taking the integral from x = 0 to x = L of both sides we have

T = Z L

0 s L −x gx(2L −x)dx (14.3)

Substituting x = 2L sin2 u 2 , dx = 2L sin u 2 cos u 2 du = L sin u gives,

T = Z π 2

0 v u u u t L 1 −2 sin2 u 2 2gL sin2 u 2 2L −2L sin2 u 2 · L sin u du

Notice that

1 −2 sin2 u 2 = 1 −2 r 1 −cos u 2 !2

= 1 −1 + cos u

= cos u

Hence,

T = L Z π 2

0 s cos u 4gL sin2 u 2 1 −sin2 u 2 · sin u du

= L Z π 2

0 s cos u sin2 u 4gL sin2 u 2 cos2 u 2 du

Simplifying,

T = s L g Z π 2

0 √cos u du

Now we have a form we can easily evaluate analytically! Using the trigonometric form of the beta function, we can express T as

T = s L g · 1 2B 3 4, 1 2

= s L g · Γ 3 4 Γ 1 2

2Γ 5 4

Upon simplifying we get

T = Γ 3 4 !2 s 2L gπ

Alternate Solution

The substitution x = L sin2 u, dx = 2L sin u cos u du into (14.3) gives

T = Z L

0 s L −x gx(2L −x)dx

= Z π/2

0 s L −L sin2 u gL sin2 u(2L −L sin2 u) · 2L sin u cos u du

= 2 s L g Z π/2

0 cos2 u p 2 −sin2 u du

Using the identity cos2 u = 1 −sin2 u then gives

T = 2 s L g Z π/2

0 cos2 u √ 1 + cos2 u du

We have already evaluated this integral in (11.9)! Plugging our result from there gives the same result,

T = Γ 3 4 !2 s 2L gπ

14.3 The Pendulum

A simple pendulum consists of a mass m suspended by a string of length L such that it can swing in a plane, as shown in ﬁgure 14.2. Find the period of the pendulum for 180◦swings.

Figure 14.2: In here, θinitial = 90. This ﬁgure was generated through the software Pysketcher

Solution

The kinetic energy of the pendulum is:

KE = m L ˙θ 2

2

Since for circular motion, vtangential = L ˙θ. Here ˙θ denotes the angu-

lar velocity, or the derivative of angular position.

If we deﬁne the potential energy to be U = 0 when the mass is at its lowest point, we can write

U = mLg(1 −cos θ)

When the string is at θ degrees from parallel. Now, we will calculate the Lagrangian.

L = KE −U

= −mgL(1 −cos θ) + m L ˙θ 2

2

We will now use Lagrange’s equation of the second kind, (14.2). Note that

∂L ∂θ = −mgL sin θ

And, ∂L ∂˙θ = mL2 ˙θ

So,

d dt ∂L ∂˙θ = mL2¨θ

Plugging our values into (14.2),

d dt ∂L ∂˙qn = ∂L ∂qn

=⇒ d dt ∂L ∂˙θ = ∂L ∂θ

∴mL2¨θ = −mgL sin θ Solving for ¨θ,

¨θ = −g sin θ L (14.4)

Note that we can not approximate sin θ ≈θ, since we are dealing with 180◦swings.

Figure 14.3: Notice that for large x, this approximation is not valid

We now want to obtain an expression for ˙θ. Consider multiplying (14.4) by ˙θ,

˙θ¨θ = −g sin θ L ˙θ

∴˙θ d ˙θ = −g sin θ L dθ

Integrating both sides,

˙θ2 2 = g cos θ L + C

Since we are considering 180◦swings, the pendulum is stationary at θ = 90◦. Hence, ˙θ = 0 when θ = π 2 and

C = 0

=⇒ ˙θ2 2 = g cos θ L

˙θ = r 2g cos θ L

Since ˙θ = dθ dt , we can separate θ and t as:

dθ dt = r 2g cos θ L

∴ dθ √ cos θ = r 2g L dt

Note that the interval θ = 0 to θ = π 2 corresponds with the interval t = 0 to t = T 4 , where T denotes the period. Thus,

Z π 2

0 dθ √ cos θ = Z T 4

0 r 2g L dt = T q 2g L 4

Solving for T,

T = 4 s L 2g Z π 2

0 dθ √ cos θ

Using (11.3),

B(x, y) = 2 Z π 2

0 cos2x−1(θ) sin2y−1(θ)dθ , R(x), R(y) > 0

We have

T = 2 s L 2gB 1 4, 1 2

We can convert this to a product of gamma function values, as shown in (11.2).

T = 2 s L 2g · Γ 1 4 Γ 1 2

Γ 3 4

= s L πg · Γ2 1 4

14.4 Point Mass in a Force Field

A point mass of mass m was released from rest at x = x0 under the inﬂuence of a force ﬁeld of magnitude F = k xn+1 for k, n ∈R+ directed towards the origin. How long would it take for the point mass to reach the origin?

Solution

Note that the case n = 1 corresponds with the inverse square law of gravity. However, we want to generalize this problem to a force of arbitrary order. Consider Newton’s second law of motion

F = ma = md2x dt2 (14.5)

Denoting velocity by v, we have

d2x dt2 = dv dt

Therefore, we can write (14.5) as

F = m dv dx dx dt = mv dv dx

By the chain rule. Since the only force acting on our point mass is due to the force ﬁeld, we begin with

− k xn+1 = mv dv dx

Rewriting the expression above and integrating both sides,

− k mxn+1 dx = v dv

Z − k mxn+1 dx = Z v dv

k mnx−n + C = v2 2 v2 = 2k mnx−n + C

Since our point mass starts at rest, we know that v = 0 when x = x0. Therefore,

C = − 2k mnxn 0

And,

v2 = 2k | mnx−n − | 2k mnxn 0

= 2k mn 1 xn −1 xn 0 ! (14.6)

Expressing this in derivative notation,

dx dt 2 = 2k mn 1 xn −1 xn 0 !

We now proceed to solve for dt so we can integrate to obtain time

dx dt = ± v u u t 2k mn 1 xn −1 xn 0 !

dt dx = ± rmn 2k · 1 q xn − | 1 | 1 xn 0

∴dt = ± rmn 2k · 1 q xn − | 1 | 1 xn 0 dx (14.7)

Notice that

1 q xn − | 1 | 1 xn 0 = 1 s | xn | 0 −xn xn 0xn

= xn/2 0 r | xn | 0 −xn xn

= xn/2 0 q x0 x n −1

Therefore, (14.7) can be rewritten as

dt = ± rmn 2k · xn/2 0 q x0 x n −1 dx

Integrating from 0 to T,

Z T

0 dt = ±xn/2 0 rmn 2k Z 0

x0 1 q x0 x n −1 dx

The substitution u = x x0 , dx = x0 du then gives

T = ±xn/2 0 rmn 2k Z 0

1 x0 q 1 un −1 du

= ±x 1+ n 2 0 rmn 2k Z 0

1 1 q 1 un −1 du

Since T is necessarily positive, we can eliminate the ± symbol.

T = x 1+ n 2 0 rmn 2k Z 1

0 1 q 1 un −1 du

T = x 1+ n 2 0 rmn 2k Z 1

0 1 q 1 un (1 −un) du

= x 1+ n 2 0 rmn 2k Z 1

0 un/2 √1 −un du

Substituting t = un, du = t 1 n−1 n dt,

T = x 1+ n 2 0 rmn 2k Z 1

0 √ t √1 −t · t 1 n−1 n ! dt

= x 1+ n 2 0 r m 2nk Z 1

0 t 1 n−1 2 √1 −tdt

= x 1+ n 2 0 r m 2nk Z 1

0 t n−1 | 1 | 2 (1 −t)−1 | 2 dt (14.8)

The reader should recognize the integral above as the main form of the beta function, deﬁned in (11.1). Using the beta-gamma relationship then gives

Z 1

0 t n−1 | 1 | 2 (1 −t)−1 | 2 dt = B 1 | 2 + 1 | n, 1 2

= Γ | n + 1 | 1 2 Γ 1 2

Γ | n + 1 | 1

= √πΓ 1 n + 1 2

Γ | n + 1 | 1

Plugging this back into (14.8),

T = x 1+ n 2 0 r m 2nk · √πΓ 1 n + 1 2

Γ | n + 1 | 1

= nx 1+ n 2 0 r mπ 2nk · Γ | n + 1 | 1 2

Γ 1 n

Notice that as the point mass approaches the origin, v gets arbitrarily large (See (14.6)). However, we know that v can not become indeﬁnitely large due to Einstein’s theory of special relativity. Moreover, issues of relativistic mass have not been accounted for. So, this calculation is not relativistically correct. However, it is a good approximation and is a good exercise in classical mechanics.
