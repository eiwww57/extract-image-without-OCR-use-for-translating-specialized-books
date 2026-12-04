# Physical Chemistry

Chapter 15

Physical Chemistry

363

15.1 Introduction

A crystal structure is an ordered arrangement of atoms, ions or molecules in a crystalline material1. The properties of any crystal structure mainly rely on the properties of the unit cell, which is the building block of any crystalline material. The unit cell is the smallest repeating unit having the symmetry of the full crystalline structure. The Coulombic forces between the constituents of the unit cell determine many properties2.

Figure 15.1: A visualization of the crystal structure of NaCl

The key quantity characterizing these Coulombic forces is called the lattice energy. The lattice energy of a crystalline solid is a

1Hook, J.R.; Hall, H.E. (2010). Solid State Physics. Manchester Physics Series (2nd ed.). John Wiley Sons. ISBN 9780471928041. 2S. Varughese, M. S. R. N. Kiran, U. Ramamurty and G. R. Desiraju. Nanoindentation in Crystal Engineering: Quantifying Mechanical Properties of Molecular Crystals. Angew. Chem. Int. Ed. 2013, 52, 2701-2712.

measure of the energy released when ions are combined to make a compound. However, some sources such as the CRC Handbook of Chemistry and Physics deﬁne it oppositely, as the energy required to convert the crystal into inﬁnitely separated gaseous ions in vacuum.

However, the lattice energy is not only determined by the interactions of the ions in the unit cell, but in the crystalline structure as a whole. The ﬁrst eﬀorts in calculating these long-range interactions were presented by the German physicist Erwin Madelung3.

Madelung gave the electrostatic potential felt by a single ion in a crystal by approximating all ions as point charges. This quantity is named as Madelung’s constant, and is used to determine the lattice energy through the Born–Landé equation.

Scientiﬁc Model

The Born-Landé equation is a means to calculate the lattice energy of a crystalline ionic compound. It was developed by the German physicist and mathematician Max Born as well as the German physicist Alfred Landé. It is given by

E = NMz+z−e2 4πϵ0r 1 n −1 (15.1)

Where

- N = 6.02214076 × 1023 denotes Avogadro’s constant. As a refresher, this number denotes the number of constituents (molecules, atoms, formula units, etc.) that are present in one mole

- M is Madelung’s constant

- z+ is the charge number of the cation 3Madelung E. (1918). Das elektrische Feld in Systemen von regelmäßig angeordneten Punktladungen. Phys. Z. XIX: 524–53

- z−is the charge number of the anion

- e = 1.6022 × 1019C (Coulombs) is the elementary charge, i.e. the magnitude of the charge of a single electron.

- ϵ0 is the vacuum permittivity

- r is the distance to the closest ion

- n is the Born exponent, which is experimentally determined

Partial Derivation. The electrostatic potential energy is

E = 1 4πϵ0 · q1q2 r

For two charges q1 and q2 separated by a distance r. Note that when we say the charge of a sodium ion Na+ is +1, we mean that it has a charge of e. Therefore,

E0 = − 1 4πϵ0 · z+z−e2 r

For any compound. To account for the virtually inﬁnite long-range interactions, we multiply by our multiplier M to get

ELR = ME0 = −Mz+z−e2 4πϵ0r

Born and Landé suggested that the repulsive attractions between the lattice ions would be proportional to 1 rn such that

ER = B rn

For a constant B. Thus,

E = ELR + ER = −Mz+z−e2 4πϵ0r + B rn (15.2)

Where E denotes the total energy. Note that E must be at a minimum when r = rc, or the equilibrium separation. This is due to the principle of energy minimization. To set that stipulation, we must ﬁnd a constant B such that

dE dr r=rc = 0

Therefore,

dE dr = Mz+z−e2 4πϵ0r2 −nB rn+1

=⇒Mz+z−e2 4πϵ0r2c −nB rn+1 c = 0

nB rn+1 c = Mz+z−e2 4πϵ0r2c

∴B = Mz+z−e2 4πϵ0n rn−1 c

Plugging B in terms of rc into (15.2) gives

E = −Mz+z−e2 4πϵ0rc + Mz+z−e2 4πϵ0n rn−1 c · 1 rnc

= Mz+z−e2 4πϵ0rc 1 n −1

■

Madelung’s constant, although primarily of interest in inorganic chemistry, is also useful in describing the lattice energy of organic salts. Izgorodina et al. (2009) have described a generalized method, named the EUGEN method, for calculating the Madelung constant for any crystal structure4.

In calculating the Madelung constant, we make a few assumptions about the ions in the crystal structure:

- The charges must have a spherically symmetric distribution of charge, i.e. a point charge or a charged metal sphere

- The charges must not overlap

- The charges must be stationary with respect to each other

Ions in a crystal lattice do not always have a spherically symmetric electron distribution, and therefore not a spherically symmetric distribution of charge.

Now that we know how the Madelung constant is used, we will explore it further. We can begin by deﬁning it mathematically:

4E. Izgorodina; et al. (2009). The Madelung Constant of Organic Salts. Crystal Growth Design. 9 (11): 4834–4839. doi:10.1021/cg900656z.

Deﬁnition

The Madelung constant of the nth ion, usually denoted as Mn, is deﬁned as

Mn = X

n̸=k zkrc rnk (15.3)

Where rnk denotes the distance between the nth and the kth ion, and the sum is taken over all ions in the lattice structure, which is virtually inﬁnite.

Application. The electric potential felt by the nth ion is:

Vn = e 4πϵ0 X

n̸=k zk rnk

Where zk denotes the number charge of the kth ion. Notice that we sum over all k, so that we can account for the long-range interactions produced by every ion in the lattice. By normalizing rnk to the distance to the closest ion, rc, we obtain

Vn = e 4πϵ0rc X

n̸=k zk rnk/rc = e 4πϵrc X

n̸=k zkrc rnk

By deﬁning the sum above as Madelung’s constant, we can write:

Vn = e 4πϵ0rc Mn

It is here where we notice the utility of the Madelung constant. We can compute the electric potential energy produced by a virtually inﬁnite array of ions by simply accounting for the electric potential generated by the closest ion. Notice that the electrostatic energy

felt by the nth ion is the electric potential acting on the ion multiplied by the ion’s charge,

En = Vn · ezn = e2znMn 4πϵ0rc

15.2 Sodium Chloride’s Madelung Constant

Let us apply our new knowledge to the test! We will try to compute the Madelung constant for sodium chloride. We will ﬁrst look at its structure.

Figure 15.2: The unit cell of sodium chloride. Here, the blue atoms represent sodium while the bigger green atoms represent chlorine.

Notice that, because of sodium chloride’s structure and symmetry, the Madelung constant has the same magnitude for both sodium and chlorine. However, the two diﬀerent Madelung constants diﬀer in sign, i.e.

MNa = −MCl

If we were to deﬁne a coordinate system, with the central atom in ﬁgure 17.1 being the origin, we can establish a series for the Madelung constant. We can also deﬁne the coordinate system such that half the lattice constant represents 1 unit. The lattice constant in this case is simply the side length of the cubic unit cell in ﬁgure 17.1. This is equivalent to what we did when we normalized the Madelung constant, as half the lattice constant is the distance to the closest ion.

We then need to sum over all possible integral (x, y, z) coordinates. By the Pythagorean theorem, the distance between the central atom at (0, 0, 0) and some arbitrary ion located at (x, y, z) is

r = p x2 + y2 + z2

Also, notice that the sodium and chlorine atoms alternate on every axis. To account for the diﬀerence in the sign of charge, we have to multiply by the factor (−1)x+y+z. Since both sodium and chlorine have the same magnitude of charge (1), we need not worry about it. The Madelung constant is then

X

(x,y,z)̸=(0,0,0) (−1)x+y+z p x2 + y2 + z2 (15.4)

But, how would we even go about evaluating this?

15.3 The Riemann Series Theorem in Action

Consider the central atom in ﬁgure 17.1. We will account for long range interactions by expanding spherically, i.e. we will consider

Neighbors Distance

6 Cl− 1

12 Na+ √ 2

8 Cl− √ 3

6 Na+ √ 4

24 Cl− √ 5

ions a distance 1 away on our coordinate axis, then ions a distance √ 2 away, and so on. We can organize this information in a table. Therefore,

MNa = 6 −12 √ 2 + 8 √ 3 −6 √ 4 + 24 √ | 5 + · · · | (15.5)

This is indeed the series given in many introductory textbooks5,6. However, this series diverges! This was proven by Emersleben in 19517. We will outline his proof here:

Proposition. The series given in (15.5) diverges.

Proof. Denote r3(n) as the number of representations of n as a sum of three squares. For example,

(±1)2 + 02 + 02 = 02 + (±1)2 + 02 = 02 + 02 + (±1)2 = 1

=⇒r3(1) = 3 · 2 = 6

5J. S. Blakemore. Solid State Physics. Saunders, Philadelphia, 1969. 6C. Kittel. Introduction To Solid State Physics. Wiley, New York, 1953. 7Emersleben, O. (1951). Das Selbstpotential einer endlichen Reihe neutraler äquidistanter Punktepaare. Mathematische Nachrichten. 4 (3−4): 468. doi:10.1002/mana.3210040140.

r3(n) is simply the denominator of the nth term in (15.5). Therefore,

MNa = ∞ X n=1 (−1)nr3(n) √n (15.6)

Now, denote LR as the number of lattice points inside or on a sphere of radius R. This can be expressed as

LR = k X n=1 r3(n) (15.7)

For √ k ≤R < √ k + 1, k ∈N+. We are essentially summing all lattice points by looking at layers of a sphere. It is easy to see that

LR −4πR3 3 = O(R2) (15.8)

For large R, the number of lattice points inside a sphere is approximately the volume of the sphere. Notice that we deﬁned LR as the number of lattice points inside and on the sphere. So the error term is only of magnitude r2 because the surface area of a sphere is 4πr2. Since limR→∞R2 R3 = 0, we can write

lim R→∞ LR R3 = 4π 3 (15.9)

We will proceed to prove that (15.6) diverges by contradiction. Assume that (15.6) converges, then

lim n→∞ r3(n) √n = 0

Now, consider letting R = √ k in (15.7) to get:

L√ k = k X n=1 r3(n)

Multiplying by k−3/2,

L√ k k3/2 = 1 k3/2 k X n=1 r3(n)

Now, denote Xn = r3(n) √n . Thus,

L√ k k3/2 = 1 k3/2 k X n=1 Xn √n

Let k > N for some suﬃciently large N ∈N. Also, let CN = max{Xn: n > N}, or the largest value of Xn on the interval n ∈ (N, ∞). Splitting the sum,

L√ k k3/2 = 1 k3/2 N X n=1 Xn √n + 1 k3/2 k X

n=N+1 Xn √n

≤ 1 k3/2 N X n=1 Xn √n + CN k3/2 k X

n=N+1 √n (15.10)

By the integral test (See Chapter 5),

k X

n=N+1 √n ≤ Z k+1

N+1 √x dx = 2 3x3/2 k+1

N+1

= 2 3 (k + 1)3/2 −(N + 1)3/2 (15.11)

Substituting (15.11) into (15.10) gives:

L√ k k3/2 ≤ 1 k3/2 N X n=1 Xn √n + 2CN 3k3/2 (k + 1)3/2 −(N + 1)3/2

= 1 k3/2 N X n=1 Xn √n + 2CN 3 k + 1 k 3/2 − N + 1 k 3/2!

Letting k →∞gives:

lim sup k→∞ L√ k k3/2 ≤2CN 3

By our assumption that (15.5) converges and the deﬁnition of convergence, we necessarily have

lim N→∞CN = 0

Thus,

lim k→∞ L√ k k3/2 = 0

However, this is a contradiction of (15.9)! Therefore, (15.5) diverges.

How could this happen? Physically, we observe these long-range interactions as deﬁned and ﬁnite. Could there be a ﬂaw with our physics in deriving the Madelung constant? Well, no. The series given in (15.4) is only conditionally convergent. Therefore, by the Riemann series theorem, the order in which we arrange the series

impacts its value. As a matter of fact, a conditionally convergent series can be made to diverge, or fail to approach any limit!

The deﬁnition given in (15.3) does not specify how to go about summing the virtually inﬁnite terms. Therefore, we need to go about summing series in a way that is physically meaningful as well as physically accurate.

Perhaps, the method we used to sum our series (expanding spheres) is incorrect. In retrospect, the expanding spheres method has no physical meaningfulness since there are no spherical crystals. Nonetheless, its simplicity makes it attractive. The correct way to sum the series in (15.4) is by the method of expanding cubes. An elementary proof for the convergence of this method is given by Borwein et Al (1985)8.

Unfortunately, there is no closed form for (15.4)9. The method of expanding cubes gives the value:

X

(x,y,z)̸=(0,0,0) (−1)x+y+z p x2 + y2 + z2 = 1.747 . . .

Which is experimentally veriﬁed. However, the rate of convergence of this sum using straightforward methods is extremely slow. Thousands of steps are required to obtain accuracy to one decimal place.

In order to accelerate computation, Bailey et Al (2006) gave the following rapidly converging series

X

(x,y,z)̸=(0,0,0) (−1)x+y+z p x2 + y2 + z2 = 12 π X

n,k≥1, odd sech2 π 2 (n2 + k2)1/2

8Borwein, D.; Borwein, J. M.; Taylor, K. F. (1985). Convergence of Lattice Sums and Madelung’s Constant. J. Math. Phys. 26 (11): 2999–3009. Bibcode:1985JMP....26.2999B. doi:10.1063/1.526675. 9Bailey, D. H.; Borwein, J. M.; Kapoor, V.; and Weisstein, E. W. Ten Problems in Experimental Mathematics. Amer. Math. Monthly 113, 481-509, 2006.

Unfortunately, the methods employed in their derivation, such as Jacobi theta functions and Mellin transforms, are outside the scope of this book.

15.4 Pharmaceutical Connections

Even though most of the properties of a crystal structure can be accurately assessed by looking at the short-range structure and interactions, it is important to note that long range Coulombic attractions are important and necessary for accuracy. This is especially relevant in the pharmaceutical industry, where long range interactions aﬀect the "bulk behavior" of crystals. Ho et Al. (2019) state that "API (Active Pharmaceutical Ingredient) physical/chemical properties across scales can signiﬁcantly inﬂuence formulation choice/composition, manufacturing route, and performance of the pharmaceutical product."10 This keys us in to the importance of the Madelung constant, and how the mathematics here indeed translates into various ﬁelds of science!

10Ho, Raimundo, et al. Multiscale Assessment Of Api Physical Properties In The Context Of Materials Science Tetrahedron Concept. Chemical Engineering in the Pharmaceutical Industry, 2019, pp. 689–712., doi:10.1002/9781119600800.ch30.

15.5 The Debye Model

Deﬁnition

The Debye model is a model developed by Dutch-American physicist and chemist Peter Debye to predict the speciﬁc heat of solidsa. This model correctly predicts the temperature dependence of the heat capacity for low temperatures and high temperatures, but fails at intermediate temperatures due to its underlying assumptions.

aDebye, Peter (1912). Zur Theorie der speziﬁschen Waerme. Annalen der Physik. 39 (4): 789–839. Bibcode:1912AnP...344..789D. doi:10.1002/andp.19123441404.

The dimensionless heat capacity is given by

C = 9Nk T TD 3 Z TD/T 0 x4ex (ex −1)2 dx

Where

- N is the number of atoms

- k is Boltzmann’s constant

- TD is the Debye temperature, which is the highest temperature in a lattice that can be achieved due to a single normal vibration

- T is the temperature

At low temperatures, TD T →∞

Hence,

C = 9Nk T TD 3 Z ∞ 0 x4ex (ex −1)2 dx

This integral can be easily evaluated. We start by using IBP with u = x4, dv = | (ex−1)2 dx: | ex

Z ∞

0 x4ex (ex −1)2 dx = " − x4 ex −1 #∞

0 − Z ∞

0 4x3 ex −1dx

We ﬁrst focus on the evaluation of the ﬁrst term. Its evaluation at x = ∞can be trivially shown to be equal to 0, but its evaluation at x = 0 requires a little more work. Using L’Hopital’s rule gives us

lim x→0 − x4 ex −1 = lim x→0 − d dxx4 d dx (ex −1)

= −lim x→0 4e−xx3

Simply plugging in x = 0 then gives us that the ﬁrst term is 0 + 0 = 0. Plugging this back into our expression for C,

C = 36Nk T TD 3 Z ∞ 0 x3 ex −1dx

Although this form was already given in (12.5), we can consider another approach. We can multiply the integral by e−x to get,

I = Z ∞

0 x3e−x 1 −e−x dx

Using the power series

1 1 −x = ∞ X n=0 xn

We can express I as:

I = Z ∞

0 x3e−x ∞ X n=0 e−xndx

Interchanging summation and integration by the dominated convergence theorem,

I = ∞ X n=1 Z ∞

0 x3e−xndx

Integrating by parts then gives

I = 3! ∞ X n=1 1 n4

= 6ζ(4) = π4 15

Which agrees with our result if we had used (12.5). Plugging this integral into the expression for C then gives

C = 12π4Nk 5 T TD 3
