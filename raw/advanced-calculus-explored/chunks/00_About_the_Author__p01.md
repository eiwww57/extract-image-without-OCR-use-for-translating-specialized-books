# About the Author

About the Author

Hi! My name is Hamza Alsamraee, and I am a senior (12th grade) at Centreville High School, Virginia. I have always had an aﬃnity for mathematics, and from a very young age was motivated to pursue my curiosity. When I entered a new school in 7th grade after moving, I encountered some new mathematics I was unequipped for. Namely, I did not know what a linear equation even was! I was rather low-spirited, as I was stuck in an ever-lasting loop of confusion in class.

My mother and father soon began teaching me to the best of their ability. Fortunately, their eﬀorts were eﬀective, and I got a B on my ﬁrst linear equations test! It was a huge improvement from being totally lost, but I wanted to know more. I did not care much about the grade, but I did care that I did not completely master the material.

I soon entered in a period of rapid learning, delving into curriculums signiﬁcantly beyond my coursework simply for the sake of mastering higher mathematics. It seemed to me that the more I explored the ﬁeld, the more beautiful the results were.

I quickly got bored of the regular algebra and geometry problems, and wanted to know if there was more to mathematics. I browsed the web for "hard math problems," and stumbled across this integral:

15

CONTENTS

Z 1

−1 r 1 + x 1 −x dx = π (1)

Well, I knew what π is, but what is that long S symbol on the left side? So, I browsed the web again, but this time asking what that "long S symbol" is. It is an integral! Cool, I thought, but what does that even mean?

Soon started a period where I was almost obsessed with those mathematical creatures! The evaluation of integrals and series quickly became a hobby, leading me to challenge myself everyday with a new integral or series that "looked" like it might yield a nice closed form.

As I delved deeper into the subject matter, I discovered the wellknown special functions such as the gamma and zeta functions. Being a physics enthusiast, I was fascinated by their applications in physics as well as in other scientiﬁc disciplines. I found my love for mathematics and science converge, and was determined to cultivate this passion.

Ever since then, I began collecting results and solutions to various problems in the evaluation of integrals and series. It was only about a year ago, due to a suggestion of one of my close friends, that I thought about compiling my results into a cohesive curriculum. I remembered my early days in doing these sorts of problems, and my frustration at the lack of quality resources. It was then that I became determined to write this book!

After I began writing the book, I began wondering how many individuals were genuinely interested in this type of mathematics. As an experiment, I set up a mathematics Instagram account by the name of daily_math_ to test the reaction to some of the book’s problems. After an overwhelmingly positive response, I was more motivated than ever to ﬁnish this book! At the time of the publishing of this book, the account has garnered over 40,000 followers

CONTENTS

globally, from middle school students to mathematics PhD’s.

Proof of (1)

This integral is truly special to me, as it marked the beginning of a period of immense investment into my passion, mathematics. Thus, I have compiled a list of proofs that I derived over the years. Even though all these proofs were arrived at independently, they exist in the literature since this integral is rather common.

Figure 1: Graph of the integrand of (1)

Proof 1. We will begin by splitting this integral from −1 to 0 and from 0 to 1 to get:

I = Z 1

−1 r 1 + x 1 −x dx

= Z 0

−1 r 1 + x 1 −x dx + Z 1

0 r 1 + x 1 −x dx

CONTENTS

Using the substitution x →−x on the ﬁrst integral,

I = − Z 0

1 r 1 −x 1 + x dx + Z 1

0 r 1 + x 1 −x dx

= Z 1

0 r 1 −x 1 + x + r 1 + x 1 −x ! dx

= Z 1

0 (1 −x) + (1 + x) p (1 −x)(1 + x) dx

= 2 Z 1

0 1 √ | 1 −x2 dx | (2)

Since

d arcsin x dx = 1 √ 1 −x2

We have:

I = 2[ arcsin x]1 0

= π

An alternate way to compute (2) is by the substitution x = sin u, dx = cos u du:

Z arcsin 1

arcsin 0 cos u p 1 −sin2 u du

= Z arcsin 1

arcsin 0 du

CONTENTS

= arcsin 1 −arcsin 0 = π 2

■

Proof 2. Consider multiplying (1) by √1 + x √1 + x

I = Z 1

−1 1 + x √ 1 −x2 dx

= Z 1

−1 1 √ 1 −x2 dx + Z 1

−1 x √ 1 −x2 dx

For the second integral, we let u = 1 −x2, −du 2 = x dx to get:

I = π −1 2 Z 0

0 1 √u du | | {z | } =0

Which can be easily argued from the fact that the integrand in the second integral is an odd function on the interval (−1, 1).

CONTENTS

Figure 2: Graph of y = x √ 1 −x2 on (−1, 1)

We therefore obtain:

I = π

Proof 3. Consider the integral reﬂection property,

Z b

a f(x) dx = Z b

a f(a + b −x) dx

Applying that to (1) gives:

I = Z 1

−1 r 1 −x 1 + x dx (3)

Adding (3) and (1) gives:

CONTENTS

2I = Z 1

−1 r 1 −x 1 + x + r 1 + x 1 −x ! dx

= Z 1

−1 2 √ 1 −x2 dx

= 2( arcsin(1) −arcsin(−1)) = 2π

Therefore,

I = π

CONTENTS
