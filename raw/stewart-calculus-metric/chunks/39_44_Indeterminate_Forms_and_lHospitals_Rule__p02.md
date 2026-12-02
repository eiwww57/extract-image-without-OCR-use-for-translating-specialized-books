# 4.4 Indeterminate Forms and l'Hospital's Rule

41. lim x l 0 cos x 2 1 1 1 2x 2 x 4 42. lim x l 0 x 2 sin x x sinsx 2d 43. lim | x l ` x sinsyxd | 44. lim | x l ` sx e2xy2

45. lim | x l 0 sin 5x csc 3x | 46. | lim x l 2` x lnS1 2 1 xD 47. lim | x l ` x 3e 2x 2 | 48. lim | x l ` x 3y2 sins1yxd

49. lim x l 11 ln x tansxy2d | 50. | lim x l sy2d2cos x sec 5x

51. lim x l 1 S x x 2 1 2 1 ln xD 52. lim x l 0 scsc x 2 cot xd

53. lim x l 01S 1 x 2 1 e x 2 1D 54. lim x l 01 S 1 x 2 1 tan21xD 55. lim x l 01 1 x 2 1 tan x | 56. lim | x l ` sx 2 ln xd 57. lim x l 01 xsx | 58. lim | x l 01 stan 2xdx

59. lim | x l 0 s1 2 2xd1yx | 60. lim x l ` S1 1 a xD bx

61. lim x l 11 x 1ys12xd | 62. lim | x l ` se x 1 10xd1yx 63. lim | x l ` x 1yx | 64. lim | x l ` x e2x

65. lim x l 01 s4x 1 1dcot x 66. lim x l 01 s1 2 cos xd sin x 67. lim | x l 01 s1 1 sin 3xd1yx | 68. lim | x l 0 scos xd1yx2

69. lim x l 01 x x 2 1 ln x 1 x 2 1 70. lim x l ` S 2x 2 3 2x 1 5D 2x11

71–72 Use a graph to estimate the value of the limit. Then use l’Hospital’s Rule to find the exact value.

71. lim x l ` S1 1 2 xD x 72. lim x l 0 5x 2 4x 3x 2 2x ;

82. Light enters the eye through the pupil and strikes the retina, where photoreceptor cells sense light and color. W. Stanley Stiles and B. H. Crawford studied the phenomenon in which measured brightness decreases as light enters farther from the center of the pupil (see the figure).

B

A

A light beam A that enters through the center of the pupil measures brighter than a beam B entering near the edge of the pupil.

They detailed their findings of this phenomenon, known as the Stiles– Crawford effect of the first kind, in an important paper published in 1933. In particular, they observed that the amount of luminance sensed was not proportional to the area of the pupil as they expected. The percentage P of the total luminance entering a pupil of radius r mm that is sensed at the retina can be described by

P −1 2 102r 2 r 2 ln 10

where  is an experimentally determined constant, typically about 0.05. (a) What is the percentage of luminance sensed by a pupil of radius 3 mm? Use  −0.05. (b) Compute the percentage of luminance sensed by a pupil of radius 2 mm. Does it make sense that it is larger than the answer to part (a)? (c) Compute lim r l 01 P. Is the result what you would expect? Is this result physically possible? Source: Adapted from W. Stiles and B. Crawford, “The Luminous Efficiency of Rays Entering the Eye Pupil at Different Points.” Proceedings of the Royal Society of London, Series B: Biological Sciences 112 (1933): 428–50.

83. Logistic Equations Some populations initally grow exponentially but eventually level off. Equations of the form

Pstd − M 1 1 Ae2kt

where M, A, and k are positive constants, are called logistic equations and are often used to model such populations. (We will investigate these in detail in Chapter 9.) Here M is called the carrying capacity and represents the maximum population size that can be supported, and A −M 2 P0 P0 where P0 is the initial population. (a) Compute lim tl ` Pstd. Explain why your answer is to be expected. (b) Compute lim Ml ` Pstd. (Note that A is defined in terms of M.) What kind of function is your result? 84. A metal cable has radius r and is covered by insulation so that the distance from the center of the cable to the exterior of the insulation is R. The velocity v of an electrical impulse in the cable is v −2cS r RD 2 lnS r RD where c is a positive constant. Find the following limits and interpret your answers. (a) lim R l r1 v (b) lim r l 01 v 85. The first appearance in print of l’Hospital’s Rule was in the book Analyse des infiniment petits published by the Marquis de l’Hospital in 1696. This was the first calculus textbook ever published. The example that the Marquis used in that book to illustrate his rule was to find the limit of the function y −s2a 3x 2 x 4 | 2 a s | 3 aax a 2 s 4 ax 3 as x approaches a, where a . 0. (At that time it was common to write aa instead of a 2.) Solve this problem. 86. The figure shows a sector of a circle with central angle . Let As d be the area of the segment between the chord PR and the arc PR. Let Bs d be the area of the triangle PQR. Find lim l 01 As dyBs d. P

Q R A(¨)

B(¨)

O ¨

87. Evaluate lim x l ` Fx 2 x 2 lnS 1 1 x x DG 88. Suppose f is a positive function. If lim xl a f sxd −0 and lim xl a tsxd −`, show that lim x l a f f sxdg tsxd −0 This shows that 0` is not an indeterminate form.

WRITING PROJECT The Origins of l’Hospital’s Rule

(b) Show that f has derivatives of all orders that are defined on R. [Hint: First show by induction that there is a poly­nomial pnsxd and a nonnegative integer kn such that f sndsxd −pnsxdf sxdyx kn for x ± 0.] 92. Let f sxd −H| x| x

1 if x ± 0 if x −0 (a) Show that f is continuous at 0. (b) Investigate graphically whether f is differentiable at 0 by zooming in several times toward the point s0, 1d on the graph of f. (c) Show that f is not differentiable at 0. How can you reconcile this fact with the appearance of the graphs in part (b)? ; 89. Find functions f and t where lim x l 0 f sxd −lim x l 0 tsxd −` and

(a) lim x l 0 f sxd tsxd −7 | (b) lim | x l 0 f f sxd 2 tsxdg −7 90. For what values of a and b is the following equation true?

lim x l 0 S sin 2x x 3 1 a 1 b x 2D −0 91. Let f sxd −H e21yx 2 0 if x ± 0 if x −0

(a) Use the definition of derivative to compute f 9s0d.

ital’s Rule was first published in 1696 in the Marquis de l’Hospital’s calculus textnalyse des infiniment petits, but the rule was discovered in 1694 by the Swiss mathian John (Johann) Bernoulli. The explanation is that these two mathematicians had into a curious business arrangement whereby the Marquis de l’Hospital bought hts to Bernoulli’s mathematical discoveries. The details, including a translation of ital’s letter to Bernoulli pro­posing the arrangement, can be found in the book by 1]. te an essay on the historical and mathematical origins of l’Hospital’s Rule. Start by ng brief biographical details of both men (the dictionary edited by Gillispie [2] is a ource) and outline the business deal between them. Then give l’Hospital’s state­ment of , which is found in Struik’s source book [4] and more briefly in the book of Katz [3]. that l’Hospital and Bernoulli formulated the rule geometrically and gave the answer in f differentials. Compare their statement with the version of l’Hospital’s Rule given in 4.4 and show that the two statements are essentially the same.

ward W. Eves, Mathematical Circles: Volume 1 (Washington, D.C.: Mathematical sociation of America, 2003). First published 1969 as In Mathematical Circles (Vole 2: Quadrants III and IV) by Prindle Weber and Schmidt.

C. Gillispie, ed., Dictionary of Scientific Biography, 8 vols. (New York: Scribner, 1981). See the article on Johann Bernoulli by E. A. Fellmann and J. O. Fleckstein in Volume II and the article on the Marquis de l’Hospital by Abraham Robinson in Volume III.

3. Victor J. Katz, A History of Mathematics: An Introduction. 3rd ed. (New York: Pearson, 2018).

4. Dirk Jan Stuik, ed. A Source Book in Mathematics, 1200 –1800 (1969; repr., Princeton, NJ: Princeton University Press, 2016). The Internet is another source of information for this project. Click on History of Mathematics for a list of reliable websites. Thomas Fisher Rare Book Library WRITING PROJECT THE ORIGINS OF L’HOSPITAL’S RULE
