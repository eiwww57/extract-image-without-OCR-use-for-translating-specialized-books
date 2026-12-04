# Appendix A

Appendix A

It is standard knowledge that the imaginary unit, i, is equal to √−1. The term "imaginary" was coined by the French polymath René Descartes in an eﬀort to devalue imaginary numbers’ validity6. In the third book of his La Géométrie, Descartes states:

Moreover, the true roots as well as the false [roots] are not always real; but sometimes only imaginary [quantities]; that is to say, one can always imagine as many of them in each equation as I said; but there is sometimes no quantity that corresponds to what one imagines, just as although one can imagine three of them in this [equation], x3−6x2+13x−10 = 0, only one of them however is real, which is 2, and regarding the other two, although one increase, or decrease, or multiply them in the manner that I just explained, one would not be able to make them other than imaginary [quantities].

However, after the pioneering work of Euler and Gauss, both acceptance and interest in imaginary numbers rose.

Interest in e and the imaginary unit ﬁrst arose from Bernoulli’s ob-

6Giaquinta, Mariano; Modica, Giuseppe (2004). Mathematical Analysis: Approximation and Discrete Processes. Springer Science Business Media. p. 121. ISBN 978-0-8176-4337-9. Extract of page 121

415

servation that:7

1 1 + x2 = 1 2 1 1 + ix + 1 1 −ix

Which, when combined with the standard integral

Z | 1 + αx = ln(1 + αx) | dx α + C

Can give us an idea of what the complex natural logarithm is. Another notable formula is due to the English mathematician Roger Cotes:8

ln(cos x + i sin x) = ix

Which was discovered in 1714. In 1748, Euler published his famous formula which states that

eix = cos x + i sin x

Proof. We will present a standard proof due to Euler. Recall the Taylor series for sin x and cos x:

sin x = ∞ X n=0 (−1)nx2n+1 (2n + 1)! = x −x3 3! + x5 5! + · · ·

cos x = ∞ X n=0 (−1)nx2n (2n)! = 1 −x2 2! + x4 4! + · · ·

Also, recall the Taylor series of the exponential function

7Bernoulli, Johann (1702). Solution d’un problème concernant le calcul intégral, avec quelques abrégés par rapport à ce calcul [Solution of a problem in integral calculus with some notes relating to this calculation]. Mémoires de l’Académie Royale des Sciences de Paris. 1702: 197–289. 8Grattan-Guinness, I. (2000). The rainbow of mathematics: a history of the mathematical sciences. New york: W.W. Norton Company.

ex = ∞ X n=0 xn n! = 1 + x + x2 2! + · · ·

Substituting x →ix in the series expansion of ex gives

eix = ∞ X n=0 (ix)n n!

= 1 + ix + i2x2 2! + i3x3 3! + i4x4 4! + · · ·

= 1 + ix −x2 | 2! −ix3 | 3! + x4 4! + · · ·

Notice that we can separate even and odd powers of x,

eix = 1 −x2 2! + x4 4! + · · · ! + i x −x3 3! + x5 5! + · · · !

The ﬁrst sum is cos x and the second sum is sin x. Therefore,

eix = cos x + i sin x (17.2)

Substituting x →−x in (17.2),

e−ix = cos x −i sin x (17.3)

Since cos(·) and sin(·) are even and odd functions, respectively. Adding (17.2) and (17.3) gives

cos x = eix + e−ix 2

While subtracting (17.2) and (17.3) gives

sin x = eix −e−ix 2i We can also derive the beautiful result

eiπ + 1 = 0

Using (17.2), which is famously known as Euler’s identity. The physicist Richard Feynman called this equation "our jewel" and "the most remarkable formula in mathematics"9. The author agrees wholeheartedly with Feynman’s assessment! It is perhaps useful to introduce another approach to deriving Euler’s formula.

Proof. Let

f(x) = cos x + i sin x

We will begin by diﬀerentiating f(x):

df dx = −sin x + i cos x

= if(x)

We now have the diﬀerential equation

9Feynman, Richard P. (1977). The Feynman Lectures on Physics, vol. I. Addison-Wesley. p. 22-10. ISBN 0-201-02010-6.

df dx = if(x)

df f(x) = idx Integrating, Z df f(x) = Z i dx

ln f(x) = ix + C =⇒f(x) = eix+C = C1eix

Now, f(0) = 1, so C1 = 1. Therefore,

eix = cos x + i sin x

We now move our discussion to the complex logarithm.

Deﬁnition

The complex logarithm is deﬁned similarly to the real logarithma. Let ex = z

Then ln z = x aSarason, Donald (2007). Complex Function Theory (2nd ed.). American Mathematical Society.

Proposition. For any complex number, there are inﬁnitely many complex logarithms.

Proof. Let z = reiθ for r, θ ∈R and r > 0. Then one value of the complex logarithm is:

ln z = ln r + iθ

However, note that z can also be represented as z = reiθ+2ikπ for any k ∈N since

e2ikπ = cos(2πk) + i sin(2πk) = 1

Taking the complex logarithm of both sides of z = reiθ+2ikπ gives,

ln z = ln r + (θ + 2kπ)i Since we can choose any k ∈N, there are inﬁnitely many values of the complex logarithm.

The complex logarithm is deﬁned as a multi-valued function. Hence, a branch is required to deﬁne the complex logarithm as a function. In most cases, we will deal with the principal value of the complex logarithm. For each complex number z ∈C \ 0, the principal value of ln z is the logarithm whose imaginary part lies in the interval (−π, π]. We can then write the principal value of the complex logarithm as

ln z = ln r + θ 2π (17.4)

For some z = reiθ. Here {·} denotes the fractional part. The interested reader should refer to chapter 8 for a survey of problems involving fractional parts.
