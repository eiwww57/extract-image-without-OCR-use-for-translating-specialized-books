# Miscellaneous

Chapter 17

Miscellaneous

401

17.1 Volume of a Hypersphere of Dimension N

The N dimensional hypersphere, or N−ball, is a generalization of the notion of a sphere to higher dimensions. A a circle of radius R (which can be regarded as a 2−ball) has the equation:

x2 + y2 ≤R2

Similarly, for 3 dimensions, the equation of a sphere of radius R is given by:

x2 + y2 + z2 ≤R2

In general, for an N−ball, its volume is the volume enclosed by

x2 | 1 + x2 | 2 + · · · + x2 | N ≤R2

17.1.1 Spherical Coordinates

To the reader that is familiar with multiple integrals and the use of spherical coordinates, this section will be rather easy. However, a brief introduction is given below.

Deﬁnition

The spherical coordinates of a point are given by (r, θ, ϕ), where

- r = p x2 + y2 + z2

- ϕ = arctan y x

- θ = arccos z r

And r, θ, ϕ denote radius, inclination, and azimuth, respectively.

Conversely, one can write:

- x = r sin θ cos ϕ

- y = r sin θ sin ϕ

- z = r cos θ

We can extend this spherical coordinate system to an arbitrary dimension. By using the notion of the Jacobian,

dnV = ∂(x1, x2, · · · , xn) ∂(r, ϕ1, · · · , ϕn−1)

= det           cos(ϕ1) | −r sin(ϕ1) | 0 | 0 | · · · | 0 sin(ϕ1) cos(ϕ2) | r cos(ϕ1) cos(ϕ2) | −r sin(ϕ1) sin(ϕ2) | 0 | · · · | 0 ... | ... | ... . . . ... 0 sin(ϕ1) · · · sin(ϕn−2) cos(ϕn−1) · · · · · · −r sin(ϕ1) · · · sin(ϕn−2) sin(ϕn−1) sin(ϕ1) · · · sin(ϕn−2) sin(ϕn−1) r cos(ϕ1) · · · sin(ϕn−1) · · · r sin(ϕ1) · · · sin(ϕn−2) cos(ϕn−1)          

= rn−1 sinn−2(ϕ1) sinn−3(ϕ2) · · · sin(ϕn−2) dr dϕ1 dϕ2 · · · dϕn−1

Where |·| denotes the determinant. In this coordinate system, there is one radial coordinate, r, and n −1 angular coordinates. The domain of each angular coordinate is [0, π], except φn−1 which has domain [0, 2π). A more detailed derivation can be found in the Blumenson (1960)1.

17.1.2 Calculation

Using spherical coordinates, the volume of an N−ball is

VN(R) = Z R

0 Z π

0 Z π

0 · · · Z 2π

0 rN−1 sinN−2(ϕ1) · · ·

sin(ϕN−2) dϕN−1 · · · dϕ2 dϕ1dr

We can write the iterated integral above as a product of integrals

VN(R) = Z R

0 rN−1dr ! Z 2π

0 dϕN−1 ! Z π

0 sinN−2(ϕ1)dϕ1

· · · Z π

0 sin(ϕN−2)dϕN−2

Evaluating the ﬁrst integral,

VN(R) = RN N Z 2π

0 dϕN−1 ! Z π

0 sinN−2(ϕ1)dϕ1

· · · Z π

0 sin(ϕN−2)dϕN−2

1Blumenson, L. E. (1960). A Derivation of n-Dimensional Spherical Coordinates. The American Mathematical Monthly. 67 (1): 63–66. doi:10.2307/2308932. JSTOR 2308932.

Notice that this is very close to the trigonometric integral form of beta function,

B(x, y) = 2 Z π 2

0 sin2x−1(t) cos2y−1(t)dt

See (11.3) for derivation. However, we need to ﬁnd a way to change the interval of our integrals to 0, π 2 . The ﬁrst integral’s change in domain is trivial to compute. But, for the integrals with a sin term, we need to notice that sinN−1(x) is symmetric around π 2 in the interval [0, π].

Figure 17.1: Graph of y = sinN x for diﬀerent values of N on x ∈ [0, π]

Therefore,

VN(R) = RN N 2 Z π 2

0 sinN−2(ϕ1)dϕ1 ! · · · 2 Z π 2

0 sin(ϕN−2)dϕN−2 !

· 4 Z π 2

0 dϕN−1 !

Now, we have a form that is equivalent to (11.3)! We can then write VN(R) as

VN(R) = RN N ·B N −1 2 , 1 2 ·B N −2 2 , 1 2 · · · B 1, 1 2 ·2B 1 2, 1 2

= RN N · Γ N−1 2 Γ 1 2

Γ N 2 · Γ N−2 2 Γ 1 2

Γ N−1 2 Γ N−3 2 Γ 1 2

Γ N−2 2

· · · Γ (1) Γ 1 2

Γ 3 2 · 2 Γ 1 2 Γ 1 2 Γ (1)

Notice that the ﬁnite product telescopes. Thus, using nΓ(n) = Γ(n + 1), we have

VN(R) = 2π N 2 RN

NΓ N 2

∴VN(R) = π N 2 RN

Γ | N | 2 + 1 (17.1)

17.1.3 Discussion

Using (17.1), the unit ball in N dimensions has volume

VN(1) = π N 2

Γ | N | 2 + 1

An interesting question might be:

When does the volume of a unit N−ball reach its maximum?

We can plot VN(1) to get an idea:

Figure 17.2: Graph of y = Vx(1)

The volume demonstrably peaks at N = 5. But, what is so special about 5? Nothing particular. If the radius were to be changed, the peak in (17.2) would shift. Consider, for example, an N−ball of radius 2 (ﬁgure (17.3)).

Which demonstrably peaks much later. This trend of larger peaks

Figure 17.3: For the case of R = 2, the volume peaks around N = 25

should be intuitive from the RN term in the numerator.

Challenge Problem

Let n ∈N be the value at which VN(R) has a maximum. Prove that:

⌊2πR2 −2e−γ⌋≤n ≤⌊2πR2 −1⌋

Hint: Use the result:a,b

log x −1 2 < ψ(x) < ln x + e−γ −1

aF. Qi and B.-N. Guo. Sharp inequalities for the psi function and harmonic numbers. arXiv:0902.2524. bN. Elezovic, C. Giordano and J. Pecaric. The best bounds in Gautschi’s inequality. Math. Inequal. Appl. 3 (2000). 239–252.

However, one feature for all radii holds true, the volume of the hy-

persphere always tends to 0 as N →∞. This is easy to show by taking the limit of VN(R):

lim N→∞VN(R) = lim N→∞ π N 2 RN

Γ | N | 2 + 1

Which can be easily shown to equal 0 by using Stirling’s formula. But, what is an intuitive explanation for this? From the deﬁnition of an N−ball, we know that the region deﬁned by

x2 | 1 + x2 | 2 + · · · x2 | N ≤R2

Gives the volume of a N−ball of radius R. For the sake of simplicity, let us consider R = 1. This argument can, however, easily be extended to any R > 0. As N grows, most xn must be close to 0. Consider the line given by:

x1 = x2 = · · · = xN

This line intersects our N−ball at ± 1 √ N , · · · , | √ | 1 N . As N →∞, this bounding region becomes smaller and smaller.

17.1.4 Applications

This brings us to the importance of this rather abstract problem. In fact, the result we obtained about the limiting behavior of VN(R) is a part of the larger curse of dimensionality:

Deﬁnition

The curse of dimensionality refers to various phenomena that arise when analyzing data in high-dimensional spaces, that do not occur in low-dimensinal space such as the 3−dimensional space we experience everyday. This expression was coined by the American mathematician Richard E. Bellman. Bellman used this expression to characterize some phenomena in dynamic programming, a method developed by Bellmana,b. aRichard Ernest Bellman (1961). Adaptive control processes: a guided tour. Princeton University Press. bRichard Ernest Bellman (2003). Dynamic Programming. Courier Dover Publications. ISBN 978-0-486-42809-3.

This phenomenon arises often in statistics and machine learning. Interestingly, with a ﬁxed amount of training data, the predictive power of a machine learning classiﬁer or regressor ﬁrst increases but then decreases. This phenomenon is named the peaking phenomenon and is similar to the trend in volume of a N−ball (See ﬁgure 17.2 and 17.3)2. Indeed, it is because the notion of N−balls is vital to data analysis in higher dimensions. Our analysis of N−balls is especially relevant to k−nearest neighbor classiﬁcation3.

17.1.5 Mathematical Connections

The notion of the volume of a N−ball appears in many ﬁelds of mathematics, especially in measure theory. For example, for any Borel set S, the following equality holds:

2Koutroumbas, Sergios Theodoridis, Konstantinos (2008). Pattern Recognition - 4th Edition. Burlington. 3Radovanović, Miloš; Nanopoulos, Alexandros; Ivanović, Mirjana (2010). Hubs in space: Popular nearest neighbors in high-dimensional data. Journal of Machine Learning Research. 11: 2487–2531.

λN(S) = 2−NVN(1)HN(S)

Where

- λN denotes the N−dimensional Lebesgue measure

- HN(S) denotes the N−dimensional Hausdorﬀmeasure

The reader should be familiar with the Lebesgue measure, which was discussed brieﬂy earlier. The Hausdorﬀmeasure is fundamental in geometric measure theory, and appears in harmonic analysis4,5.

4Morgan, F. (2016). Geometric measure theory: a beginners guide. Amsterdam: Academic Press. 5Toro, T. (2019). Geometric Measure Theory–Recent Applications. Notices of the American Mathematical Society, 66(04), 1. doi: 10.1090/noti1853

Part V

Appendices

413
