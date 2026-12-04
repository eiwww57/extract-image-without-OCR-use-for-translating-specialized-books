# Statistical Mechanics

Chapter 16

Statistical Mechanics

381

16.1 Introduction

Statistical mechanics may be a new ﬁeld for the reader. Nonetheless, it is one of the pillars of modern physics, along with general relativity and quantum mechanics. Primarily, the concepts of the ﬁeld are necessary for any calculations in physical systems that have a large number of degrees of freedom.

Deﬁnition

In statistical mechanics, a degree of freedom is a scalar quantity describing the microstate of the system. A microstate is simply a speciﬁc microscopic conﬁguration of a thermodynamic system.

The ﬁeld derives from concepts in statistics as well as physical principles1. To describe a system. statistical mechanics introduces the notion of a statistical ensemble which was introduced by the American scientist Josiah Willard Gibbs in 19022. In Gibbs’ seminal book Elementary Principles in Statistical Mechanics, he accounted for several thermodynamic properties of large systems in terms of the statistics of ensembles. This, along with the works of James Clerk Maxwell and Ludwig Boltzmann, established the foundations of statistical mechanics.

Deﬁnition

The statistical ensemble is a collection of many possible states of a system, each assigned a certain probability. Simply put, a statistical ensemble is a probability distribution for the state of the system.

1Tolman, R. C. (1938). The Principles of Statistical Mechanics. Dover Publications. ISBN 9780486638966. 2Gibbs, Josiah Willard (1902). Elementary Principles in Statistical Mechanics. New York: Charles Scribner’s Sons.

Now, there are three main ensembles deﬁned for any isolated system occupying a ﬁnite volume:

- Microcanonical ensemble

- Canonical ensemble

- Grand canonical ensemble

These ensembles are the primary means by which statistical mechanics derives its theoretical predictions. After a brief introduction to this ﬁeld, we will now transition into the applications of the mathematics we have learned!

16.2 Equations of State

The reader might recall the ideal gas law from chemistry,

PV = nRT (16.1)

Where:

- P denotes the pressure

- V denotes the volume

- n denotes the number of moles of gas

- R denotes the ideal gas constant

- T denotes the absolute temperature (in kelvins)

The equation was ﬁrst stated by the French physicist Émile Clapeyron as a combination of the less inclusive gas laws of Boyle, Charles,

Avogadro, and Gay-Lussac3. This equation is the equation of state of the hypothetical ideal gas. An ideal gas is a theoretical gas composed of a large number of randomly moving point particles whose only interactions are perfectly elastic collisions. However, this is far from true, especially for gases in high pressure, low temperature settings. Furthermore, gases with large particles also deviate from ideal behavior.

Nonetheless, the ideal gas serves as a ﬁrst model in thermodynamics and statistical mechanics. In more advanced curricula, corrections to this model are introduced. One correction is the compressibility factor.

Deﬁnition

The compressibly factor, usually denoted as Z, is a correction factor which describes the deviation of a real gas from ideal gas behaviour. It is deﬁned as:

Z = PV nRT Notice that for an ideal gas, Z = 1 by the ideal gas formula (16.1).

Before we proceed, we need to make note of statistical mechanics’ use of the number of particles instead of the number of moles. Moreover, note that the ideal gas constant is given by:

R = Ak

Where A denotes Avogadro’s constant and k denotes Boltzmann’s constant. Therefore, we can express the ideal gas law as

3Clapeyron, E. (1834). Mémoire sur la puissance motrice de la chaleur. Journal de l’École Polytechnique (in French). XIV: 153–90. Facsimile at the Bibliothèque nationale de France (pp. 153–90).

PV = NkT

Where N denotes the number of particles.

16.3 Virial Expansion

One way to approximate Z is by using the virial expansion. We will begin by deﬁning the particle density as

ρ ≡N V

=⇒ P kT = ρ

Now, consider writing Z as a power series in ρ:

Z = 1 + B2ρ + B3ρ2 + · · ·

The coeﬃcients B2, B3, · · · are often represented by Taylor series in 1 T . The biggest correction to ideal gas behavior will be our ﬁrst coeﬃcient, B2. It is given by

B2(T) = −2π Z | r2 | e−u(r)/(kT) −1 dr

Where u(r) gives the potential energy at r.

16.3.1 Lennard-Jones Potential

Scientiﬁc Model

The Lennard-Jones potential is a simple model that approximates the interaction between a pair of neutral atoms or molecules. A form of this interatomic potential was ﬁrst proposed in 1924 by John Lennard-Jonesa. The most common version of this model is given by:

VLJ(r) = 4ϵ "σ r 12 − σ r 6#

aLennard-Jones, J. E. (1924). On the Determination of Molecular Fields. Proc. R. Soc. Lond. A, 106 (738): 463–477. Bibcode:1924RSPSA.106..463J, doi:10.1098/rspa.1924.0082

Where

- ϵ is the depth of the potential well

- σ is the ﬁnite distance at which the inter-particle potential is zero

- r is the distance between the particles

Due to its mathematical simplicity, the Lennard-Jones potential is used extensively in computer simulations of chemical phenomena even though more accurate models exist. The r−12 term, which is the repulsive term, describes Pauli repulsion at short ranges due to overlapping electron orbitals (See Pauli exclusion principle), and the r−6 term describes attraction at long ranges due to electric dipole ﬂuctuations (Van der Waals force, or dispersion force).

With this interaction potential, the ﬁrst virial coeﬃcient is given by:

B2 = −2π Z ∞

0 r2 " exp −VLJ(r) kT −1 # dr

= −2π Z ∞

0 r2  exp  −4ϵ kT "σ r 12 − σ r 6# −1  dr

Where exp denotes the exponential function, i.e. exp(x) = ex. Substituting x = r | σ, dx = 1 | σdr gives:

B2 = −2πσ3 Z ∞

0 x2  exp −4ϵ kT 1 x12 −1 x6 ! −1  dx

Substituting again with T ∗= kT ϵ ,

B2 = −2πσ3 Z ∞

0 x2  exp −4 T ∗ 1 x12 −1 x6 ! −1  dx

Challenge Problem

Show that the above expression can be expressed asa:

B2 = −2 ∞ X n=1 1 4n!Γ 2n −1 4 1 T ∗ (2n+1)/4

This series converges rapidly for T ∗> 4.

aReichl, L. E. (2017). A modern course in statistical physics. Weinheim: Wiley-VCH.

16.4 Blackbody Radiation

Every object spontaneously and continuously emits electromagnetic radiation. To be more precise, any object with a temperature above 0 kelvin emits electromagnetic radiation. This radiation is a distribution of light with diﬀerent frequencies. The hotter the object, the higher frequencies it generates. That is why when a piece of metal is heated, it starts to glow with a mildly dull red color and then progresses to a brighter yellow, a color with a higher frequency.

Even the person reading this right now is generating light! However, much of this light is in the infrared spectrum, making it invisible to the unassisted human eye. Nonetheless, it is still energy that can be harnessed for power.

Conversely, all objects absorb electromagnetic radiation to some degree as well. We deﬁne an object that absorbs all radiation falling on it, at all wavelengths, as a black body.

The spectral radiance, Bν, of a body describes the amount of energy it emits at diﬀerent radiation frequencies. When a black body is at a uniform temperature, its emission has a characteristic frequency distribution that depends on the temperature. This emission is called black-body radiation.

Now, we go back about 100 years to the year 1900. The model used to calculate the spectral radiance of a black body was the Rayleigh-Jeans law given by

Bλ(T) = 2ckT λ4

Where

- λ is the wavelength

- c is the speed of light

- k is Boltzmann’s constant

- T is the absolute temperature

We can also write the Rayleigh-Jeans law in terms of the frequency, ν,

Bν(T) = 2ν2kT c2

The British physicist Lord Rayleigh derived the λ−4 dependence of the spectral radiance based on both classical physical arguments and empirical facts4. Then, a more complete derivation that included the proportionality constant was presented by Rayleigh and Sir James Jeans in 1905.

Notice the word classical in the above paragraph. As it turns out, this theory fails and demonstrates a key error in the understanding of physics at the time. As for why the theory is erroneous, recall that a black body emits a distribution of light frequencies. So, we might perhaps want to integrate Bν(T) over all ν to gauge how much energy an object is emitting

Z ∞

0 Bν(T) dν = Z ∞

0 2ν2kT c2 dν

2kT c2 " ν3 3 #∞

0 = ∞

Which diverges! But, this can not be true. The energy an object is emitting must be ﬁnite. This theoretical malfunction would be named the ultraviolet catastrophe. The problem is, the law correctly predicts experimental results for ν < 105 GHz but fails to do

4Kutner, Mark L. (2003). Astronomy: A Physical Perspective. Cambridge University Press. p. 15. ISBN 0-521-52927-1.

so as frequencies reach the ultraviolet region of the electromagnetic spectrum.

Figure 16.1: The black curve, representing the Rayleigh-Jeans law, diverges from the observed intensity. Image by Darth Kule - Own work, Public Domain, https://commons.wikimedia.org/w/index. php?curid=10555337

Enter stage right the revolutionary German physicist Max Planck, also known as the father of quantum mechanics (Which was due to this topic!). Planck showed that the spectral radiance of a body for frequency ν at absolute temperature T is given by

Bν(ν, T) = 2hν3 c2 1 e hν kT −1

Where h denotes the Planck constant. Note that Bν has the unit

"power per unit surface area per unit solid angle per unit frequency emitted." To derive the power emitted per unit area, we have to calculate the integral

P A = Z ∞

0 Bνdν Z 2π

0 dφ Z π/2

0 cos θ sin θ dθ

= π Z ∞

0 Bνdν

Substituting x = hν | kT , dν = kT | h dx gives:

Z ∞

0 Bν dν = 2h c2 kT h 4 Z ∞ 0 x3 ex −1dx

It is here where we see that we can use (16.2). However, we can derive that formula here! We begin by letting

f(α) = Z ∞

0 xα ex −1dx

Now, consider the integral deﬁnition of the Gamma function

Γ(z) = Z ∞

0 xz−1e−xdx

Then the substitution x = nu, dx = n du for some n ∈N+ yields:

Γ(z) = Z ∞

0 nzuz−1e−nudu

∴1 nz = 1 Γ(z) Z ∞

0 uz−1e−nudu

We can now sum both sides from n = 1 to ∞.

∞ X n=1 1 nz = ∞ X n=1 1 Γ(z) Z ∞

0 uz−1e−nudu

By the dominated convergence theorem, we can interchange summation and integration to get

∞ X n=1 1 nz = 1 Γ(z) Z ∞

0 uz−1 ∞ X n=1 e−nudu

We can then easily evaluate the sum on the RHS by the power series expansion of | 1−x. | 1

=⇒ ∞ X n=1 1 nz = 1 Γ(z) Z ∞

0 uz−1 1 1 −e−u −1 du

= 1 Γ(z) Z ∞

0 uz−1e−u 1 −e−u du

We can multiply by eu eu to get:

∞ X n=1 1 nz = 1 Γ(z) Z ∞

0 uz−1 eu −1du

Notice that for R(z) > 1, the RHS is equivalent to ζ(z). Therefore,

ζ(z)Γ(z) = Z ∞

0 uz−1 eu −1du (16.2)

Which is a beautiful formula. It gives rise to this interesting result,

16.5. FERMI-DIRAC (F-D) STATISTICS

Z ∞

0 u eu −1du = π2 6

We can then use (16.2) to determine that

Z ∞

0 x3 ex −1dx = ζ(4)Γ(4) = 6 · π4 90 = π4 15

Back to our original problem, we have that

P A = π5 15 2h c2 kT h 4

= 2π5k4 15h3c2 ! T 4

This is the Stefan–Boltzmann law, which is used in a variety of applications. Markedly, it is used in astrophysics to calculate the temperature of stars!

16.5 Fermi-Dirac (F-D) Statistics

Fermi–Dirac statistics describe a distribution of particles over energy states in systems consisting of many identical particles that obey the "Pauli exclusion principle". It is named after the Italian physicist Enrico Fermi and English physicist Paul Dirac5,6.

5Fermi, Enrico (1926). Sulla quantizzazione del gas perfetto monoatomico. Rendiconti Lincei (in Italian). 3: 145–9., translated as Zannoni, Alberto (1999-12-14). On the Quantization of the Monoatomic Ideal Gas. arXiv:condmat/9912229. 6Dirac, Paul A. M. (1926). On the Theory of Quantum Mechanics. Proceedings of the Royal Society A. 112 (762): 661–77. Bibcode:1926RSPSA.112..661D. doi:10.1098/rspa.1926.0133. JSTOR 94692.

Scientiﬁc Model

The Fermi-Dirac (F-D) distribution characterizes a system of identical fermions (particles with half integer spin) in thermodynamic equilibrium. In that scenario, the average number of fermions in a single-particle state i is given by the sigmoid functiona:

ni = 1 e(Ei−µ)/kT + 1 (16.3)

aReif, F. (1965). Fundamentals of Statistical and Thermal Physics. McGraw–Hill. ISBN 978-0-07-051800-1.

Where

- k is Boltzmann’s constant

- T is the absolute temperature

- Ei is the energy of a single-particle state i

- µ is the total chemical potential

Fermions include all quarks and leptons, as well as all composite particles made of an odd number of these. They can be either elementary particles (electrons) or composite particles (protons). The F-D distribution is most frequently applied to electrons, which have spin 1 2. The F–D distribution is only valid if the number of fermions in the system is large enough so that adding fermions has a negligible eﬀect on µ.

Derivation. We begin by noting the Pauli Exclusion Principle:

16.5. FERMI-DIRAC (F-D) STATISTICS

Scientiﬁc Law

The Pauli exclusion principle was formulated by Austrian physicist Wolfgang Pauli in 1925 for electrons, and later extended to all fermions with his spin–statistics theorem of 1940a. It states that two or more identical fermions cannot occupy the same quantum state within a quantum system simultaneously.

aPauli, Wolfgang (1980). General principles of quantum mechanics. Springer-Verlag. ISBN 9783540098423.

So we have the restriction that in our system, each allowed energy state si can accommodate one and only one fermion. We can also set the restrictions that

- N, the number of fermions in the system, is a ﬁxed number

- P i EiNi, the total energy of the system, is constant

Now, consider the problem of placing Ni indistinguishable fermions in the ith level into Si states. This is simply:

Wi = Si Ni = Si! (Si −Ni) ! Ni!

Therefore, the total number of ways to arrange indistinguishable fermions in a multi-level system is

W = Y i Wi = Y i Si! (Si −Ni) ! Ni!

Where the product is taken over all i. We now seek to set Ni values such that we maximize W using our basic optimization tools. Remember from the fundamental laws of thermodynamics that

the most likely distribution is that with the largest amount of microstates. But, before we proceed we need to take the natural logarithm of W. Simply put, solving d (ln W) = 0 is much simpler than solving d(W) = 0. Since

d (ln W) = d(W) W

And W̸ = 0, we are justiﬁed in this step. Taking the natural logarithm of W,

ln W = X i ln (Si! ) −ln | (Si −Ni)! | −ln (Ni! )

Since we are dealing with a large number of fermions, we can use Stirling’s formula from (1.5).

ln x! = x ln x −x

For large x. Applying this approximation gives:

ln W = X i Si ln (Si) −Si −(Si −Ni) ln (Si −Ni)

+ (Si −Ni) −Ni ln (Ni) + Ni

= X i Si ln (Si) −(Si −Ni) ln (Si −Ni) −Ni ln (Ni)

Now, we are in a comfortable place to perform our optimization.

d ln W dNi = X i ∂W ∂Ni

16.5. FERMI-DIRAC (F-D) STATISTICS

d (ln W) = X i ∂W ∂Ni dNi (16.4)

Since dSi dNi = 0 (Si is a constant with respect to Ni), we can write:

∂W ∂Ni = ln (Si −Ni) + 1 −ln (Ni) −1

= ln Si Ni −1 (16.5)

Plugging this value into (16.4),

d (ln W) = X i " ln Si Ni −1 # dNi

Now, our optimization step.

X i " ln Si Ni −1 # dNi = 0

But, we have the restrictions:

- There is a ﬁxed number of particles

- The energy of the system is constant

Although many readers are familiar with how to deal with such constrained problems (Using Lagrange multipliers), a brief introduction to Lagrange multipliers will be provided.

Theorem

The method of Lagrange multipliers is a strategy for ﬁnding the local maxima or minima of a function subject to equality constraintsa. The method for one constraint can be summarized as follows: in order to ﬁnd the stationary points of f(x) under the constraint g(x) = 0, ﬁnd the stationary points of:

L(x, λ) = f(x) + λg(x)

Where λ is the Lagrange multiplier.

aHoﬀmann, Laurence D.; Bradley, Gerald L. (2004). Calculus for Business, Economics, and the Social and Life Sciences (8th ed.). pp. 575–588. ISBN 0-07-242432-X.

This method is advantageous since it allows optimization problems to be solved without explicit parameterization in terms of the constraints. Therefore, the method of Lagrange multipliers is very popular in solving challenging constrained optimization problems. Using this method gives the two constraints:

N − X i Ni = 0

E − X i EiNi = 0

Therefore,

L(x, λ1, λ2) = ln W + λ1  N − X i Ni  + λ2  E − X i EiNi 



In general, we can maximize W using dL dNi = 0,

16.5. FERMI-DIRAC (F-D) STATISTICS

∂W ∂Ni = λ1 + λ2Ei

Using (16.5) and exponentiating both sides„

ln Si Ni −1 = λ1 + λ2Ei

Si Ni −1 = eλ1+λ2Ei

∴Ni = Si 1 + eλ1+λ2Ei

For some constants λ1, λ2. Now, our focus shifts to trying to evaluate λ1, λ2. Recall Boltzmann’s law, which states that:

S = k ln W = kL(x, λ1, λ2)

Where S denotes entropy. We can then see that

∂S ∂N = kλ1 , ∂S ∂E = kλ2

We can now utilize the thermodynamic equation

dE = TdS −PdV + µdN

=⇒dS = 1 T (dE + PdV −µdN)

=⇒ ∂S ∂N E,V = kλ1 = −µ T

∂S ∂E N,V = kλ2 = 1 T

Solving for λ1, λ2

λ1 = −µ kT

λ2 = 1 kT

Therefore,

ni = 1 e(Ei−µ)/kT + 1
